# Engineering Knowledge Transfer: Development Checkpoint

Brand target: **Srednoff.Agency Codex Engineering Pack**. Edition: Principal
Engineering & Human Knowledge Transfer. The stable runtime version stays
`v2.2.0` until release criteria are met. No remote changes are in scope.

## ExecPlan

- [x] Preserve the checked-out release lineage and reuse its evidence helpers,
  root-cause, TDD and review skills.
- [x] Implement the private CLI, signed assessment/publication checks and
  bounded EKT routing.
- [x] Verify contribution identities and add a scoped curriculum and public
  branding preview.
- [ ] Close integration, adversarial review and supported platform evidence.
- [ ] Prepare v2.3.0 only after the full release criteria pass.

## Local changes

- `scripts/engineering_knowledge.py`, `tests/test_engineering_knowledge.py`:
  bounded Git fingerprints, evidence-backed draft validation, exercise/attempt
  state, SQLite, review scheduling, export/delete, externally signed levels
  and a separate publication gate.
- `scripts/srednoff-os-domain-router.ps1`, `scripts/skill_catalog.py`:
  explicit EKT command recognition and reuse of existing native profile packs.
- `scripts/srednoff-os-hook.ps1`: opt-in block for recognized publication in
  repositories that require the human gate.
- `AGENTS.md`, `.agent/QUALITY_GATE.md`, `docs/engineering-knowledge.md`,
  `docs/README.md`, `docs/principal-engineering.md`, `.agent/PLANS.md`,
  `.agent/SREDNOFF_OS_PUBLIC_CORE_BOUNDARY.md`: bounded workflow, privacy
  and verified-source curriculum.
- `README.md`, `README.ru.md`, `.github/assets/srednoff-os-banner.svg`,
  `RELEASE.md`, `QUALITY.md`, `CHANGELOG.md`,
  `PRINCIPAL_ENGINEERING_UPGRADE_REPORT.md`, `.srednoff-package.json`,
  this report: preview branding and
  explicit separation from the historical stable release.

## Remaining work

The local gate does not intercept raw publication through all tools. An
independent, protected signer trust policy and repository/operator enforcement
are required for mandatory external publication. EKT writes only on explicit
workflow invocation; selection does not by itself generate lessons. Open-ended
work can be self-reported or independently signed by a reviewer; there is no
automatic model grading or verified spoken evaluation. The initial curriculum
uses checked public PR metadata and selected changed code/tests. It is not a
comprehensive live replay of upstreams, history or maintainer comments.
No new runtime model switching, skill aliases, or default exported human
handoff fields were added.

## Capability disposition

| Logical capability | Canonical implementation in this checkpoint |
|---|---|
| Engineering knowledge transfer | Private draft validation and task-close workflow; no automatic host event writer |
| Code explanation | Required execution, diff and before/after sections plus existing engineering workflows; no separate explanation engine |
| Root-cause tutoring | Existing Staff Debugger and evidence-linked prompts |
| Knowledge assessment | One deterministic prediction family, self-report and signed human levels; no qualitative model grader |
| Technical English | Vocabulary and oral sections, English defense prompts; no speech scoring |
| Blind debugging | Candidate prompt and workflow isolation guidance, not a controlled exam sandbox |
| Architecture defense | Existing Principal Code Reviewer, signed human rubric and trade-off prompts |
| Interview simulation | Initial written/oral PR defense flow; adaptive follow-ups are instructor-led |
| Spaced repetition | Deterministic review intervals from local attempts; stale patch exercises cannot extend the original gate evidence |
| Human competency memory | Versioned local SQLite, signed level history, export and delete; no personal narrative in public artifacts |

## Source receipts

Read-only `gh pr view --json author,state,mergeCommit,headRefOid,files,title`
identified `srednoff888-art` as author of all eight selected PRs. Reviewed
relevant changed test/implementation excerpts with `gh pr diff`. Pinned
merged receipts: PostHog #5842 `8ec7e4ad33b1e6abe31bfb406e1fd46a5397f014`;
Elastic esdiag #470 `9e0b7d4f4b244912feb98e7b159da7ef931d2741`;
Elastic #4245 `6bd5d06bbc04d01bc3f1df9977c0c88b75cd2797`;
Sentry #2478 `25acf0adeb915e03143885c4f49773be3863b738`. Open proposals
are marked as such in the curriculum. The
[PostHog engineering hiring handbook](https://posthog.com/handbook/people/hiring-process/engineering-hiring)
informs interview format only; no confidential material was copied.

## Verification

| Command or check | Observed result |
|---|---|
| `python -m unittest discover -s tests` | Exit 0; 85 total, 84 passed, 1 Unix-only skip. Run before the last destination-host tightening. |
| `python -m unittest discover -s tests -p test_engineering_knowledge.py -v` | Exit 0 on final EKT code; 7/7, including signed host/repository mismatch, gitlinks and project opt-in hook. `git diff --check`: exit 0. |
| `python -m unittest discover -s benchmarks -p 'test_*.py'` | Exit 0; 27 total, 25 passed, 2 environment skips; harness regressions only. |
| `skill_catalog.py index --relative-base . --output .codex/skill-index.json --check`, `audit --output .codex/srednoff-os/skill-quality-report.json --check`, `skill_maintenance.py inventory --checked-on 2026-11-16 --output .codex/srednoff-os/maintenance-inventory.json --check` | All exit 0; 416 indexed skills. |
| `python scripts/skill_maintenance.py upstream-lock`, `python scripts/engineering_memory.py` | Exit 0; 31 upstream mappings, no memory promotion. |
| `python scripts/validate_engineering_examples.py` | Exit 0, PARTIAL: Python, Node and TypeScript runtime PASS. Standalone TypeScript, Go/Go seeds, Rust, C++, Kotlin BLOCKED by local dependencies. |
| `scripts/srednoff-os-status.ps1 -ProjectPath .`, `scripts/srednoff-os-doctor.ps1 -ProjectPath . -RunEvals -Json` | Exit 0; status OK; Doctor 49 OK, 0 FAIL, 1 historical project warning. |
| Selector, quality modes, security fixtures | 61/61, 5/5 plus GOD checks, 18/18. Explicit GOD + TURBO + EKT kept turbo/48; unrelated prose did not activate EKT. |
| Kernel, source, donor and docs PowerShell validators; PowerShell AST and Git Bash `-n` | Exit 0; 4,500 records; three tracked Bash files checked. |
| Native profile and Codex app-server `skills/list` | Exit 0; max 6, installed and discovered all 5 in isolation, no discovery errors. |
| Windows install/update/handoff fixtures | Covered by the local application suite. Full package-specific live upgrade and hosted Windows/Ubuntu CI NOT_RUN for this preview. |
| Independent review | External trust policy, signed destination and excluded gitlinks addressed; the destination includes host, repository and ref after re-review. |

## Rollback and remote rename

Disable EKT by not invoking the optional commands (unless policy requires
them; in that case keep publication blocked). Roll back tracked components
by reverting the reviewed local checkpoint or by deploying the previous
public package to a separate test home first. The three-way updater preserves
custom files and never removes new files automatically. Private learning
state is separate: use `export` before intentionally deleting lessons. Keep
private data out of cloned packages, backups shared externally and commits.

GitHub description draft: **Independent Codex engineering toolkit for
evidence-first development and human engineering practice. Better agents.
Better engineers.**

Future commands, **not executed**, after explicit owner approval and verified
slug availability:

```powershell
gh api -X PATCH repos/srednoff888-art/srednoff-os -f name=srednoff-codex-pack
gh repo view srednoff888-art/srednoff-codex-pack --json nameWithOwner,url,defaultBranchRef
git remote set-url origin https://github.com/srednoff888-art/srednoff-codex-pack.git
git ls-remote --exit-code origin refs/heads/main
gh release list --repo srednoff888-art/srednoff-codex-pack
gh workflow list --repo srednoff888-art/srednoff-codex-pack
```

Verify old clone URLs, README badges and release download redirects before
updating public references in one scoped commit. Never reuse the old slug
while consumers depend on GitHub redirects.
