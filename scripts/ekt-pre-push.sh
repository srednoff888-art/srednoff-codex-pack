#!/usr/bin/env bash
# Install only from a reviewed package on the independent publisher account.
set -euo pipefail
: "${EKT_PUBLISHER_HOME:?Publisher learning home required}"
: "${EKT_VERIFIER:?Absolute path to reviewed engineering_knowledge.py required}"
: "${EKT_TRUSTED_SIGNERS:?Publisher-controlled signer file required}"
: "${EKT_REPLAY_DIRECTORY:?Publisher-controlled nonce ledger required}"
: "${EKT_LESSON_ID:?An externally approved lesson is required}"
: "${EKT_DESTINATION:?Exact externally approved destination required}"
exec python "$EKT_VERIFIER" --home "$EKT_PUBLISHER_HOME" pre-push "$EKT_LESSON_ID" \
    --trusted-signers "$EKT_TRUSTED_SIGNERS" --replay-directory "$EKT_REPLAY_DIRECTORY" \
    --destination "$EKT_DESTINATION" --remote-url "${2:?Git remote URL required}"
