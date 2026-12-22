#!/bin/bash

if ! command -v jq >/dev/null 2>&1; then
  echo "WARNING: git-guardrails hook requires 'jq' to inspect commands; skipping check." >&2
  exit 0
fi

INPUT=$(cat)
COMMAND=$(printf '%s\n' "$INPUT" | jq -r '.tool_input.command // empty')

if [ -z "$COMMAND" ]; then
  exit 0
fi

DANGEROUS_PATTERNS=(
  "git push"
  "git reset --hard"
  "git clean -fd"
  "git clean -f"
  "git branch -D"
  "git checkout \."
  "git restore \."
  "push --force"
  "reset --hard"
  "git[[:space:]]+lfs[[:space:]]+unlock\b.*[[:space:]](--force|-f)([[:space:]]|$)"
)

for pattern in "${DANGEROUS_PATTERNS[@]}"; do
  if printf '%s\n' "$COMMAND" | grep -qE "$pattern"; then
    echo "BLOCKED: '$COMMAND' matches dangerous pattern '$pattern'. Protected binary/LFS assets and remote branches require explicit human execution." >&2
    exit 2
  fi
done

# Allow read-only --dry-run while blocking destructive git lfs prune
if printf '%s\n' "$COMMAND" | grep -qE "git[[:space:]]+lfs[[:space:]]+prune\b" && ! printf '%s\n' "$COMMAND" | grep -qE "[[:space:]]--dry-run([[:space:]]|$)"; then
  echo "BLOCKED: '$COMMAND' runs 'git lfs prune' without '--dry-run'. Protected LFS objects require explicit human execution." >&2
  exit 2
fi

exit 0
