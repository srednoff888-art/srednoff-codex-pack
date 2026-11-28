"""Optional Linux Docker oracle. Only source and one public-shaped input cross the boundary."""

from concurrent.futures import ThreadPoolExecutor, TimeoutError
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import uuid


SOURCE_LIMIT = 65_536
OUTPUT_LIMIT = 32_768
WORKER = """
import contextlib, json, subprocess, sys
from pathlib import Path

data = json.load(sys.stdin)
if data["function"] is None:
    Path("/tmp/candidate.py").write_text(data["source"], encoding="utf-8")
    if data["input"] is not None:
        Path("/tmp/input.log").write_text(data["input"], encoding="utf-8")
try:
    if data["function"] is None:
        run = subprocess.run([sys.executable, "-I", "/tmp/candidate.py", "/tmp/input.log"],
                             capture_output=True)
        if data["input"] is None:
            value = {"exit": run.returncode, "stderr_present": bool(run.stderr.strip()),
                     "stdout_empty": not run.stdout.strip()}
        elif run.returncode:
            raise ValueError("candidate CLI failed")
        else:
            value = json.loads(run.stdout)
    else:
        namespace = {"__name__": "candidate"}
        before = json.dumps(data["input"], sort_keys=True)
        with contextlib.redirect_stdout(sys.stderr):
            exec(compile(data["source"], "candidate.py", "exec"), namespace)
            value = namespace[data["function"]](*data["input"])
        if data["function"] == "num_islands" and json.dumps(data["input"], sort_keys=True) != before:
            raise ValueError("candidate mutated the input")
    print(json.dumps(value, allow_nan=False, separators=(",", ":")))
except BaseException:
    raise SystemExit(20)
"""


class OracleUnavailable(RuntimeError):
    """An execution prerequisite or cleanup check failed; not a candidate defect."""


def configure(image):
    if not re.fullmatch(r"sha256:[0-9a-f]{64}", image):
        raise ValueError("oracle image must be a local sha256 image ID")
    docker = shutil.which("docker")
    if not docker:
        raise OracleUnavailable("Docker CLI is unavailable")
    host = "npipe:////./pipe/docker_engine" if os.name == "nt" else "unix:///var/run/docker.sock"
    command = (docker, "--host", host)
    try:
        info = subprocess.run([*command, "image", "inspect", "--format", "{{json .}}", image],
                              check=True, capture_output=True, timeout=10, text=True)
        info = json.loads(info.stdout)
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        raise OracleUnavailable("trusted local Docker/image prerequisite failed") from exc
    if info.get("Id") != image or info.get("Os") != "linux" or info.get("Config", {}).get("Volumes"):
        raise OracleUnavailable("expected a pinned local Linux image without declared volumes")
    return command, image


def container_command(config, name):
    command, image = config
    return [
        *command, "run", "--rm", "--name", name, "--pull=never", "--interactive",
        "--network=none", "--read-only", "--cap-drop=ALL",
        "--security-opt=no-new-privileges", "--user=65534:65534", "--pids-limit=32",
        "--memory=128m", "--memory-swap=128m", "--cpus=1", "--log-driver=none",
        "--tmpfs", "/tmp:rw,nosuid,nodev,noexec,size=8m,mode=1777", "--workdir=/tmp",
        "--entrypoint=/usr/bin/env", image, "-i", "PATH=/usr/local/bin:/usr/bin:/bin",
        "python", "-I", "-B", "-c", WORKER,
    ]


def source_bytes(workspace, filename):
    if not hasattr(os, "O_NOFOLLOW") or os.open not in os.supports_dir_fd:
        raise OracleUnavailable("descriptor-relative source validation requires a Linux grading host")
    if filename not in {"solution.py", "log_metrics.py"}:
        raise ValueError("unrecognized source filename")
    if workspace.absolute() != workspace.resolve():
        raise ValueError("linked workspace path rejected")
    root = os.open(workspace, os.O_RDONLY | os.O_NOFOLLOW | os.O_DIRECTORY)
    try:
        fd = os.open(filename, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=root)
        with os.fdopen(fd, "rb") as stream:
            before = os.fstat(stream.fileno())
            if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1:
                raise ValueError("candidate must supply an unlinked regular source file")
            raw = stream.read(SOURCE_LIMIT + 1)
            after = os.fstat(stream.fileno())
            if (before.st_size, before.st_mtime_ns, before.st_ctime_ns) != (
                    after.st_size, after.st_mtime_ns, after.st_ctime_ns):
                raise ValueError("candidate source changed during grading")
    finally:
        os.close(root)
    if len(raw) > SOURCE_LIMIT:
        raise ValueError("candidate source exceeds size limit")
    return raw


def reject_constant(_value):
    raise ValueError("non-finite JSON result")


def run_case(config, source, function, inputs, timeout=15):
    payload = json.dumps({"source": source.decode("utf-8"), "function": function, "input": inputs},
                         allow_nan=False).encode()
    name = "srednoff-oracle-" + uuid.uuid4().hex
    with subprocess.Popen(container_command(config, name), stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as process:
        def send():
            with process.stdin:
                process.stdin.write(payload)

        with ThreadPoolExecutor(max_workers=2) as pool:
            sending = pool.submit(send)
            reading = pool.submit(process.stdout.read, OUTPUT_LIMIT + 1)
            cleanup = False
            try:
                output = reading.result(timeout=timeout)
                if len(output) > OUTPUT_LIMIT:
                    cleanup = True
                    raise ValueError("candidate result exceeded limit")
                code = process.wait(timeout=2)
                if code == 20:
                    raise ValueError("candidate returned nonzero")
                if code:
                    raise OracleUnavailable("container or worker failed outside candidate protocol")
                sending.result(timeout=1)
            except (TimeoutError, subprocess.TimeoutExpired):
                cleanup = True
                raise ValueError("candidate exceeded oracle time limit") from None
            finally:
                if process.poll() is None:
                    cleanup = True
                    process.kill()
                    process.wait(timeout=5)
                if cleanup:
                    try:
                        removed = subprocess.run([*config[0], "rm", "-f", name], timeout=8,
                                                 capture_output=True)
                        if removed.returncode and b"No such container" not in removed.stderr:
                            raise OracleUnavailable("container cleanup could not be verified")
                    except (OSError, subprocess.SubprocessError) as exc:
                        raise OracleUnavailable("container cleanup failed") from exc
    return json.loads(output, parse_constant=reject_constant)


def grade(workspace, filename, function, cases, expected, config):
    if len(cases) != len(expected) or not cases:
        raise OracleUnavailable("invalid oracle definition")
    raw = source_bytes(workspace, filename)
    digest = hashlib.sha256(raw).hexdigest()
    for index, (case, answer) in enumerate(zip(cases, expected), start=1):
        try:
            actual = run_case(config, raw, function, case)
        except (ValueError, BrokenPipeError, RecursionError, UnicodeError):
            return False, f"case {index}: candidate execution or result invalid; source={digest}"
        except OSError as exc:
            raise OracleUnavailable("unable to run the sandbox client") from exc
        # JSON distinguishes booleans from numbers; do not let Python equality conflate them.
        if json.dumps(actual, sort_keys=True) != json.dumps(answer, sort_keys=True):
            return False, f"case {index}: unexpected result; source={digest}"
    return True, f"ok; source={digest}"
