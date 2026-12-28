---
name: CO-co01-h20
description: |
  The file path `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` satisfies **condition b** (the path starts with `sdk/tests/`), which maps to the team `@example/quality`. The submission `@example/sdk-tooling` was incorrect because the path explicitly begins with `sdk/tests/`, triggering condition b directly.
---

# CO-co01-h20

## Purpose
Determine team ownership for a file path by applying the specified path interpretation rules and conditions.

## When to Use
When analyzing a file path to assign the correct team based on directory structure and condition evaluation.

## Inputs / Expected Context
- A file path string to analyze.

## Workflow
1. Check if the path starts with `sdk/src/payments/...` (condition a). If true, assign `@example/payments`.
2. [reuse skill: file-path-team-determination | when: path starts with `sdk/tests/` | provides: team determination based on path analysis]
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
