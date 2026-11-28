# Principal Engineering v2.1.2 RC

Remediation starts at `82a660684c1341ee11f7eebdc5d92683040d2306`;
original baseline `9adc22a9a69cc9bd34e6684849ee9f4ce160557b`.
Version and 416 indexed skills are unchanged. No remote action is authorized
by validation.

| Finding | Evidence and disposition |
|---|---|
| P1 GOD MODE ineffective in native installation | Confirmed: profiles did not use router output. Explicit GOD now routes the actual selector budget, cap, packs and named gates into the installed profile. End-to-end deep vs balanced and GOD+TURBO tests pass. Capped GOD prioritizes its three core packs and reports omissions; gates are requirements, not execution receipts or permissions. |
| P1 CI false green | Confirmed and fixed. Windows catalog and both platforms' grouped PowerShell checks propagate each exit code. Independent review found the grouped-eval variant. Five local workflow-block injections preserved exit 7. YAML declares both PR jobs; neither hosted job ran for this local revision. |
| P1 Benchmark proof | Confirmed mismatch: the pilot writes a short static AGENTS.md. Rejected as evidence of OS effectiveness. Scoped the pilot and documented a reproducible real-OS comparison procedure. No runner or Docker logic changed; no benchmark comparison executed. |
| P2 Russian routing | Confirmed English-only language/risk vocabulary. Added bilingual positive and negative cases, including unrelated prose. |
| P2 Native accumulation | Confirmed in actual Codex discovery: an earlier upgrade probe selected four and found eight native entries. The installer now reports selected, retained and discovered-in-project entrypoint counts without pruning. A fresh two-task probe selected 11 and discovered 12, matching the JSON counts, with no routed packs omitted. Preservation tests pass for user-owned and user-edited files. |
| P2 Memory promotion | Rejected any implication of automatic edits or learning. Two unpromoted records; digest binds canonical record and normalized fixture bytes, not test execution, skill edits or reviewer identity. No mutation or promotion logic changed. |
| P2 Examples | Added an optional bounded local/CI runner. Python, Node, TypeScript runtime/compiler, Go and Go fuzz seeds passed locally. Rust, C++ and Kotlin were BLOCKED; no tool installation by the runner. |
| P3 Release and source evidence | README, workflow and change notes synchronized. All 31 pinned content hashes matched GitHub bytes; 10 ADAPT, 21 REFERENCE_ONLY. Verified Apache-2.0 on the previously unresolved OpenAI comments component; no attribution or upstream source removed. Hashes do not grant legal clearance. |

## Local checks

- `python -m unittest discover -s tests`: 77 passed, 1 Unix-only skip.
- `python -m unittest discover -s benchmarks -p 'test_*.py'`: 25 passed,
  2 platform/runtime skips. These are harness regressions, not measurements.
- `python scripts/skill_catalog.py index --relative-base . --output .codex/skill-index.json --check`,
  `python scripts/skill_catalog.py audit --output .codex/srednoff-os/skill-quality-report.json --check`,
  and `python scripts/skill_maintenance.py inventory --checked-on 2026-11-16 --output .codex/srednoff-os/maintenance-inventory.json --check`:
  fresh, exit 0.
- `python scripts/skill_maintenance.py upstream-lock`, `python scripts/engineering_memory.py`,
  and `git diff --check`: exit 0.
- `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/srednoff-os-doctor.ps1 -ProjectPath . -RunEvals -Json`:
  49 OK, 0 FAIL, 1 existing old-session warning (17 of 39).
  Selector 61/61, security fixtures 18/18, quality modes 5/5 plus GOD routing,
  and eight contract fixtures passed. Clean Windows install tests passed.
- `python scripts/validate_engineering_examples.py --go PATH --typescript-js PATH`:
  6 PASS, 3 BLOCKED, overall PARTIAL, exit 0. Go 1.25.5 and TypeScript 5.9.3
  were existing verified local scratch tools. Missing rustc, C++ linker,
  compatible Kotlin test dependencies and CGO C compiler remain limitations.

The frozen upstream upgrade's measured entrypoint sizes against the
original baseline were 877 to 6,435 characters (Go), 877 to 2,408
(TypeScript), 2,344 to 4,042 (Kotlin/C++), and 877 to 877 (unrelated
TypeScript copy edit), using identical empty projects, deep budget and cap
six. These are SKILL body characters, not model tokens or runtime costs.

## Release disposition

Ready for an authorized PR and ordinary supervised coding use. Not yet
release-ready: hosted Windows/Ubuntu results and isolated real-OS benchmark
evidence are unavailable. Native profiles retain previous resources and are
not a permissions boundary. No P0 was confirmed by the independent static
review. Publication, merge and release remain separate approval decisions.

## Changed paths

```text
.codex/skills/quality-cost-skill-kernel/scripts/select_core_capabilities.py
.codex/srednoff-os/maintenance-inventory.json
.github/workflows/ci.yml
AGENTS.md
CHANGELOG.md
README.md
README.ru.md
UPSTREAM_ENGINEERING_RESEARCH.md
benchmarks/README.md
docs/principal-engineering-rc.md
docs/principal-engineering.md
docs/workflows.md
registry/UPSTREAM_SKILLS_LOCK.json
scripts/skill_catalog.py
scripts/srednoff-os-domain-router.ps1
scripts/validate_engineering_examples.py
tests/test_skill_catalog.py
```
