---
name: github-research
description: Use this skill before architecture, dependency, integration, parser, bot, UI, deployment, or non-trivial bugfix tasks. It forces Codex to search GitHub, compare open-source solutions, check licenses, and extract reusable patterns without copying unsafe code.
---

# GitHub Research Skill

When this skill triggers, do the following:

1. Identify the exact technical problem.
2. Generate 5–10 GitHub search queries.
3. Find at least 5 relevant repositories/examples/issues, if available.
4. Compare:
   - stars;
   - recency;
   - license;
   - stack;
   - tests;
   - README quality;
   - issues/PR health;
   - architecture quality.
5. Extract reusable patterns.
6. Reject unsafe or stale patterns.
7. Produce a concise decision.

## Contribution policy

Read the target repository's current contributing guide and AI/contribution disclosure terms before proposing a patch. Search existing issues and competing PRs for the same cause. Record restrictions that prevent submission; a verified technical fix is not submission authorization.

Output:

```md
## GitHub Research

Search intent:
-

Repos checked:

| Repo | Relevance | Useful pattern | Risk |
|---|---|---|---|
|  |  |  |  |

Decision:
- Adopt:
- Adapt:
- Avoid:
- Build ourselves:

Implementation impact:
-
```

Never copy code unless the license is compatible and the user/project can legally use it.
