# Engineering Knowledge Transfer: v2.3.0 Release Record

**Srednoff.Agency Codex Engineering Pack**, Principal Engineering & Human
Knowledge Transfer. Finalization starts from locally validated
`77be324ae361c19e6ef06df34bac4b7cf5206a86`. The release branch is versioned
`v2.3.0`; publication is a separate gate. The RC evidence below is
historical and not a substitute for CI on the release revision.

## Stable-line acceptance

An isolated Codex CLI turn completed against a loopback Responses fixture
with no API key, no external model call and a reviewed one-shot hook trust
scope. The actual Stop handler persisted exactly one evidence-linked lesson.
The exercise issued without its answer; a deterministic fixture answer did
not increase the L0 proficiency level. Explicit completion captured a
tracked dirty change, and a second call returned IDLE. No real human
assessment or persistent hook trust was created by this test.

The scenario passed on the installed CLI and separately on the
checksum-verified upstream stable CLI 0.172.0. Stable-line regression work
separates package readiness from hook configuration and runtime trust, and
prioritizes explicit EKT skill packs within the existing native profile cap.

See the [release workflow](https://github.com/srednoff888-art/srednoff-codex-pack/actions/workflows/ci.yml)
for platform evidence tied to the release commit. Historical run counts
below must not be substituted for that commit's checks.

## Release candidate continuation

- Opt-in Git completion capture and an explicit `begin` / `complete` fallback:
  `scripts/engineering_knowledge_completion.py`, `hooks.example.json`.
- SQLite v2 migration with a v1 snapshot, generated receipts, private backup,
  and exclusive replay receipts: `scripts/engineering_knowledge.py`.
- Independent publisher's exact-ref Git pre-push wrapper:
  `scripts/ekt-pre-push.sh`. Remote ruleset setup is a deployment recipe.
- Regression coverage: `tests/test_engineering_knowledge.py`; setup,
  custody and unavoidable bypasses: `docs/engineering-knowledge.md`.

### Upgrade and rollback

Use a reviewed local RC checkout and an exact v2.2.0 public checkout. Set
`$Previous` and `$Candidate` to those paths and `$InstallHome` to the target
Codex home. Stop Codex and take a private backup of the home first:

```powershell
python "$Candidate/scripts/update_installed_library.py" --package "$Candidate" --previous-package "$Previous" --home "$InstallHome"
python "$Candidate/scripts/update_installed_library.py" --package "$Candidate" --previous-package "$Previous" --home "$InstallHome" --apply
python "$Candidate/scripts/update_installed_library.py" --package "$Previous" --previous-package "$Candidate" --home "$InstallHome"
python "$Candidate/scripts/update_installed_library.py" --package "$Previous" --previous-package "$Candidate" --home "$InstallHome" --apply
```

The last two commands are rollback, not part of normal upgrade. Review both
dry-runs first. The updater preserves custom files and does not remove
RC-only files. Remove only the opt-in Stop configuration when rolling back.
For an older EKT development checkout, restore its private v1 snapshot
offline if its reader cannot use v2. v2.2.0 itself shipped without EKT.

### RC evidence before hosted CI

| Check | Result |
|---|---|
| Local Codex CLI `0.171.0-alpha.13.2`: generated app-server schema; isolated `hooks/list` | Exit 0. Runtime exposed Stop and discovered the actual command handler without errors; trust remained ungranted. A live model turn invoking Stop was NOT_RUN. Synthetic Stop behavior and explicit completion are covered by tests. [Codex hook contract](https://learn.chatgpt.com/docs/hooks). |
| Exact published v2.2.0 archive to isolated RC upgrade | Exit 0. Fresh installer copied the four checked helper/hook scripts byte-for-byte and registered no hooks; upgrade changed 57 files and preserved one customization conflict; reverse update restored v2.2.0 with 47 changes. All 5 personal/config/hook/skill/private-state fixtures were byte-identical. |
| `python -m unittest discover -s tests -p test_engineering_knowledge.py -k prepush -v` | Exit 0; 2 tests passed. Signed fixture, exact HTTPS endpoint/refs/old OID, replay rejection, URL-specific redirect settings and TLS enforcement; no real publication or human attestation. |
| Final `python -m unittest discover -s tests -v` and `python -m unittest discover -s benchmarks -p "test_*.py" -v` | Exit 0 each; application 90 passed / 1 platform skip; harness 25 passed / 2 environment skips. |
| Skill index, audit, maintenance inventory, upstream lock, failure memory, kernel/source/donor/docs validators, fast skill validation | Exit 0 each. 416 skills, 4,500 script-only records, 31 pinned upstream mappings; no memory promotion. |
| `python scripts/validate_engineering_examples.py` | Exit 0, PARTIAL: Python, Node, TypeScript runtime passed. TypeScript compiler, Go, Rust, C++ and Kotlin checks blocked by local toolchain availability. |
| `scripts/srednoff-os-status.ps1 -ProjectPath .` and `scripts/srednoff-os-doctor.ps1 -ProjectPath . -RunEvals -Json` | Exit 0. RC status OK; Doctor 49 OK, 1 WARN (historical project entrypoints), 0 FAIL. Selector 61/61, security fixtures 18/18, quality modes 5/5 plus GOD MODE. |
| `scripts/srednoff-os-mode-router.ps1 -Brief ... -Json` | Exit 0. GOD MODE deep/32, TURBO turbo/48, GOD MODE + TURBO turbo/48. |
| PowerShell AST, PSScriptAnalyzer, Git Bash syntax, hook JSON and banner XML | Exit 0; four shell files parsed. ShellCheck NOT_RUN locally (not installed). |
| Independent static review | Applied shipped hook examples, external publisher custody, exact URL matching, one-use receipts, v1 backup before migration and before-Git redirect policy. Narrow redirect re-review found no remaining P1 under the documented independent-publisher boundary. |
| Hosted Windows/Ubuntu CI and mandatory remote review status | NOT_RUN; no publication, tag, push or rename performed. |

Disposition: **locally validated release candidate**, not a published stable
release. A real trusted Stop invocation, hosted CI and the optional remote
enforcement deployment remain separate checks. Local enforcement is binding
only on the independent publisher's supported workflow; a user who controls
that environment can change or bypass the local policy. Recorded historical
competency levels are not re-attested by a dashboard read, and fixture
signatures do not demonstrate actual human proficiency.

## ExecPlan

- [x] Preserve the checked-out release lineage and reuse its evidence helpers,
  root-cause, TDD and review skills.
- [x] Implement the private CLI, signed assessment/publication checks and
  bounded EKT routing.
- [x] Verify contribution identities and add a scoped curriculum and public
  branding preview.
- [x] Prepare local v2.3.0-rc.1, review its trust boundaries and verify the
  isolated Windows install, upgrade and rollback.
- [ ] Run hosted CI and decide whether to publish v2.3.0 after authorization.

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

## Original checkpoint limitations

The local gate does not intercept raw publication through all tools. An
independent, protected signer trust policy and repository/operator enforcement
are required for mandatory external publication. EKT writes only on explicit
workflow invocation; selection does not by itself generate lessons. Open-ended
work can be self-reported or independently signed by a reviewer; there is no
automatic model grading or verified spoken evaluation. The initial curriculum
uses checked public PR metadata and selected changed code/tests. It is not a
comprehensive live replay of upstreams, history or maintainer comments.
No new runtime model switching, skill aliases, or default exported human
handoff fields were added. The release candidate changes above supersede
the original explicit-only completion path and add exact local Git pre-push
verification. Independently operated remote enforcement remains optional.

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

Repository migration commands, to run only by an authorized owner after
verifying slug availability:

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
