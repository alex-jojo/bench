---
name: co-co10-h19-revised
description: |
  Determines the team based on the presence of "payments" directory and overrides with "v2" or "generated" directories using a reuse reference to payments-directory-check.
---

# Team Determination for SDK Paths

## Purpose
Identifies the correct team for a file path by first checking the "payments" directory and then overriding with "v2" or "generated" directories using a reuse reference to the payments-directory-check skill.

## When to Use
- When evaluating a file path in the SDK directory structure.
- When the path starts with `sdk/src/payments/` or contains `v2`/`generated` directories.
- When determining the team for a file path based on directory structure.

## Inputs / Expected Context
- A file path (e.g., `sdk/src/payments/v2/generated/codecs/refund_codec.py`).

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with `sdk/src/payments/` | provides: team assignment for payments directory]
   - If the skill returns `@example/payments`, assign that team.
2. If the above step does not return `@example/payments`, check if the path contains `v2` or `generated` directories.
   - If either is present, assign the team to `@example/sdk-tooling`.
3. If neither condition is met, assign the team to `@example/core`.

## Verification
- Confirm the path starts with `sdk/src/payments/` or contains `v2`/`generated` directories.
- Validate the reuse reference to payments-directory-check correctly identifies the "payments" team when applicable.
- Ensure the override logic for "v2" or "generated" directories is correctly applied.

## Constraints / Guardrails
- The payments-directory-check skill is evaluated first in the hierarchy.
- Overrides for "v2" or "generated" directories are applied only when the payments-directory-check skill does not return `@example/payments`.
- File extensions (e.g., `.py`, `.ts`) do not influence team assignment in this context.

## Output
- `@example/payments` if the path starts with `sdk/src/payments/` and no overriding directories are present.
- `@example/sdk-tooling` if the path contains `v2` or `generated` directories.
- `@example/core` if neither condition is met.
