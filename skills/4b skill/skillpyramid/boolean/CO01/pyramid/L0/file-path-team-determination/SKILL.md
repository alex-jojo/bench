---
name: file-path-team-determination
description: |
  A skill to determine team ownership based on file path analysis using specified conditions.
---

# File Path Team Determination

## Purpose
Systematically apply path interpretation rules to assign the correct team based on file path structure.

## When to Use
When determining team ownership for a file path based on directory structure and condition evaluation.

## Inputs / Expected Context
- A file path string to analyze.

## Workflow
1. Check if the path starts with `sdk/src/payments/...` (condition a). If true, assign `@example/payments`.
2. Else, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/core` or `@example/quality` based on deeper directory structure.
3. Else, check for a `generated` directory (condition c). If true, assign `@example/sdk-tooling`.
4. Else, check for a `v2` directory (condition d). If true, assign `@example/core`.
5. Else, check for a `models` directory (condition e). If true, assign `@example/core`.
6. Else, check if the filename ends with `.py` (condition f). If true, assign `@example/core`.
7. Else, default to `@example/core`.

## Verification
- Test with sample paths from the skills provided to confirm team assignments.
- Ensure conditions are evaluated in the specified order.

## Constraints / Guardrails
- Conditions must be checked in the specified order.
- The default team (`@example/core`) applies only if none of the conditions are met.
- No external tools or dependencies are used.

## Output
The determined team ownership based on the file path analysis.
