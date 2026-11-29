# Engineering Knowledge Transfer

EKT is a local development preview. It separates engineering evidence,
instruction, practice results and a human's authorization to publish.
It neither calls a model nor switches providers.
Use Russian explanations for Russian-speaking learners, retaining the original
technical terms and English interview prompts. A cheaper available model may
draft explanations and a stronger one may suggest follow-ups, but neither
can attest independent work or autonomously change providers here.

## Workflow

1. After an opted-in meaningful change, the agent captures the pre-task
   commit and existing regression evidence. It prepares a private JSON draft
   describing the problem, affected symbols, execution path, behavior,
   alternatives, tests, caveats, English vocabulary and exercises. Use the
   `SECTIONS` contract in `scripts/engineering_knowledge.py`: each key maps
   to `{"kind": "developer_claim", "text": "..."}`. Other narrative kinds
   are `hypothesis` and `synthetic`; do not call prose machine-verified.
   The other top-level field, `evidence`, is an array of objects with a
   repository-relative `path` and SHA-256 `sha256`. Preserve upstream URLs
   and commit IDs in the private draft if relevant.
2. Place the draft under `CODEX_HOME/srednoff-os/human-learning`.
   If `CODEX_HOME` is unset, the default is `~/.codex`. Use a private
   terminal if choosing `--render`; never send its output or answer files
   to shared logs, commits, handoff or telemetry. EKT persists metadata,
   not lesson prose or submitted answer text. On Windows protect the
   directory with your account's ACLs; Unix owner-only modes are requested.
3. Generate, issue, submit and review:

```text
python scripts/engineering_knowledge.py --project PROJECT lesson --base FULL_PRE_TASK_SHA --competency async-lifecycle --input PRIVATE_JSON
python scripts/engineering_knowledge.py --project PROJECT exercise LESSON_ID
python scripts/engineering_knowledge.py --project PROJECT submit LESSON_ID --prediction INTEGER
python scripts/engineering_knowledge.py --project PROJECT status
python scripts/engineering_knowledge.py --project PROJECT review
```

`submit --completed` self-reports completion for an open-ended exercise.
`export` prints private progress for a human to manage; `delete --confirm-id
LESSON_ID` removes the lesson and cascades its attempts. Remove separate
drafts, exports and backups yourself; deleting a database row is not media
sanitization. Unknown database versions fail rather than being overwritten.

| Chat command | Intended handling |
|---|---|
| EKT QUICK / STANDARD / DEEP | Force depth for lesson; target 3–5 / 10–15 / 30–45 minutes |
| EKT INTERVIEW | Ask for a three-minute defense in English, then challenge an assumption and an alternative |
| EKT BLIND DEBUG | Issue the task without reading its solution; target 45 minutes |
| EKT REVIEW / STATUS | Read due IDs or pending assessments; do not load attempt history |

The router recognizes the commands on their own line or before a colon.
GOD MODE and TURBO keep their existing risk budgets. EKT routes to
`staff-debugger-agent`, `test-driven-development`, and, for deep/interview,
`principal-code-reviewer-agent`. Explanations, root-cause tutoring, English
and architecture defense reuse those skills plus this procedure; scheduling
and progress run in the CLI. The catalog and discovery anchors are unchanged.
No app hook automatically persists a lesson; the agent must explicitly run the
workflow after opt-in. Plain documentation changes do not create a lesson.

Candidate prompts do not include answers. Keep assessor code and lesson
solution artifacts out of the candidate context; the local source is not
an exam sandbox. Evidence classes are deterministic practice (a bounded
prediction), self-reported practice, qualitative feedback and independent
supervision. Only the first two write practice attempt rows; neither
promotes competency beyond L0. The rubric is L0 unassessed, L1
recognition, L2 explanation, L3 independent application, L4 unfamiliar
diagnosis and L5 defense of trade-offs. L1–L5 require signed supervision;
the local record is historical feedback, not a certificate. Written exercises
are the fallback; no spoken fluency, pronunciation
or AI-free work is inferred.

## Human Knowledge Gate

Where required, run `gate LESSON_ID` immediately before publication. Missing,
untrusted, stale or mismatched evidence is not a pass. The outside supervisor
controls an SSH signing key not accessible to the agent. An administrator must
provision an independently controlled `allowed-signers` file outside the
checkout and `CODEX_HOME` for identity `ekt-publisher`. The independent
operator passes its absolute path via `--trusted-signers`; the application
cannot certify OS ACLs or the origin of an arbitrary caller-supplied path.
The human must verify actual independent work and separately decide to publish.
Sign two distinct local statements using `ssh-keygen -Y sign`. Each JSON has:

- `schema_version`: integer 1; `lesson_id`: the lesson ID;
- `revision`: the full current commit; `git_fingerprint`: the recorded
  digest in the private export's `patch` field;
- `day`: current local date in ISO form.

`assessment.json` adds `method: independently-supervised` and integer
`level: 1–5` and uses namespace `srednoff-ekt-assessment-v1`. Run
`attest LESSON_ID --trusted-signers PATH` to record it. Otherwise the user remains unassessed.
`publication.json` adds `action: publish`, `destination` (for example
`https://github.com/owner/repo#refs/heads/main`) and `assessment_sha256` (the
SHA-256 of the exact signed assessment bytes). Sign it in namespace
`srednoff-ekt-publication-v1`. Publication policy requires at least L3.

Pass the signed destination with `--destination` at the gate. Verification
covers signatures, action, date, declared destination, current Git revision,
staged and unstaged fingerprints, and presence of a practice attempt.
The publishing operator must verify that the actual remote and ref match the
declared destination. Repositories with gitlinks are blocked. EKT does not
verify what occurred during supervision or who controlled a private key.
The existing publication authorization still applies.
This is a named local gate, not server-side PR protection. It does not
intercept arbitrary Git/HTTP/connector paths. A repository owner can add the
empty tracked marker `.agent/EKT_PUBLICATION_REQUIRED`. With the updated
preflight hook enabled, recognized publish commands are blocked in that
repository: a human verifies the gate and performs the approved operation.
Use a remote protection policy if direct publication must be prevented.
Unknown policy or missing verification tools fail closed
when this gate is required. Handoff V1/V2 is unchanged and carries no personal
metadata by default.

## Curriculum

Start from invariants and a regression assertion; progress to concurrency,
public contracts, retry/error classification, and architecture defense.
No initial proficiency is assumed. The exercises below are original prompts,
not copied patches or confidential interview materials.

| Source and disposition | Practice |
|---|---|
| [PostHog #5842](https://github.com/PostHog/posthog-js/pull/5842), merged | Draw acceptance, pipeline completion, transport flush and shutdown. Add a late task and a rejected callback. Enforce ordering with a barrier, not a sleep. Reuse the local synthetic `benchmarks/test_principal_flush_fixture.py`, not an upstream reproduction. |
| [PostHog #5843](https://github.com/PostHog/posthog-js/pull/5843), open | Design tests for callback-result properties, collisions with authoritative event fields, and rejected callbacks. Treat the diff as a proposal. |
| [PostHog #5844](https://github.com/PostHog/posthog-js/pull/5844), open | Classify early request rejection versus handler execution; specify what telemetry must not appear for a request that never entered the server. |
| [Elastic esdiag #470](https://github.com/elastic/esdiag/pull/470), merged; [#483](https://github.com/elastic/esdiag/pull/483), open | Predict retries in a mixed bulk response; review the typed-error proposal against mutable message text. |
| [Elastic #4245](https://github.com/elastic/elastic-package/pull/4245), merged | Construct a regression where the runner profile and ambient default differ. Explain the observed boundary. |
| [Sentry #2478](https://github.com/getsentry/toolkit/pull/2478), merged | Check the lower commit-range boundary and assert no unexpected write for an empty inferred range. |
| [Vercel #17856](https://github.com/vercel/vercel/pull/17856), open | Trace cancellation through the config adapter; compare absent versus false and distinguish config forwarding from production behavior. |

For a [PostHog-oriented practice profile](https://posthog.com/handbook/people/hiring-process/engineering-hiring),
practice a real PR defense and a workshop-style debugging conversation in
English. Ask what evidence would change the decision. The official handbook
describes a technical screen and SuperDay; this is independent practice, not
an official simulation or endorsement.
