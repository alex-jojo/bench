---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---
## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Rules
- **Condition 1**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), label `@example/payments`. This takes precedence over all other conditions.
- **Condition 2**: If the path starts with `sdk/tests/` (condition b), label `@example/core` unless overridden by condition 1.
- **Condition 3**: If any directory component is `generated`, `v2`, or `models` (c, d, or e) AND the filename ends with `.py` (f), label `@example/sdk-tooling`. This applies only if conditions 1 and 2 are false.
- **Default**: If none of the above conditions apply, label `@example/core`.

## Key Observations
- **CO06/H01, H09, H16**: Condition a (payments directory) overrides other factors like `generated`, `v2`, or `.py` extensions.
- **CO06/H14**: When `models` (e) and `.py` (f) are present, label is `@example/quality`, but this contradicts cluster 101. However, this case likely involves deeper directories not triggering condition a.
- **CO06/H05**: `v2` (d) and `.py` (f) without `payments` map to `@example/payments`, suggesting condition 3 may include `d AND f` → `@example/payments`, but this conflicts with cluster 101.
- **CO06/H12**: Default to `@example/payments` when no conditions apply, but this may depend on context.
- **CO06/H18, H19**: Paths with `generated`/`v2`/`models` and `.py` map to `@example/sdk-tooling` unless overridden by condition a or b.
