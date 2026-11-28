# Engineering Benchmark Report

The v3 pilot grader never imports candidate code into its own Python
process. A reviewed, preloaded Linux Docker image selected by exact local
SHA-256 ID must be available through the local daemon. Each case gets a
fresh container and only its candidate source and individual input via
stdin. Expected outputs remain in the parent. No workspace/reference
mounts, no network, and no automatic pulls. The parent bounds source,
output and wait; the container profile drops capabilities and limits
resources. Candidate stdout is data, never an authoritative receipt.

The CLI requires a fresh output directory and explicit
`--allow-non-publishable-pilot --oracle-image sha256:...`. This does not
create an agent-facing isolation boundary: an agent's platform sandbox
may still allow reads outside its candidate workspace. Do not call this a
blind or production-hardened benchmark. A dedicated Linux host or VM, a reviewed
daemon, no sensitive image contents and independent agent-side isolation
are prerequisites for stronger claims. No unsafe host fallback is available.
The pilot omits parent secrets from its CLI environment and tells the agent
not to execute candidate code itself. This is not an operating-system
enforcement of agent behavior or a claim about the provider's credentials.

| Check | Status |
|---|---|
| Docker argument policy, output comparison, no hidden sample file in the workspace, missing Docker and image checks | Covered by local tests |
| Live benign Docker UID/environment/scratch isolation smoke | NOT_RUN locally: no Docker or configured WSL Linux distribution |
| Actual host escape prevention, network and resource enforcement | Not attested by command-generation unit tests |
| Historical PostHog #5842 baseline | Prior Git object validation retained; application build and grading NOT_RUN |
| Model arms A/B/C/D, comparative scores and cost | NOT_RUN; no measurements or publication claim |

Local benchmark suite: 25 passed, 2 skipped (live Docker and Linux descriptor prerequisites).
The isolated worker protocol was separately exercised with known benign
fixtures; this is not a test of Docker isolation. Native Windows/Linux
support differs: the OS installer still supports Windows, but live
benchmark execution requires Linux for descriptor-relative no-follow reads.
