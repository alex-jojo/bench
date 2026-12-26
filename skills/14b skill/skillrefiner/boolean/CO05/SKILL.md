---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---
## Routing Procedure
Evaluate conditions in order. Use the first matching condition. If none apply, use the default.

## Conditions
1. **If** the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition **a**), **then** label `@example/payments`.
2. **Else if** the path starts with `sdk/tests/` (condition **b**) **and** the filename ends with `.py` (condition **f**), **then** label `@example/payments`.
3. **Else if** the path contains `generated` (c), `v2` (d), or `models` (e) **and** the filename ends with `.py` (f), **then** label `@example/sdk-tooling`.
4. **Else if** the path contains `generated` (c) **and** `v2` (d), **then** label `@example/core`.
5. **Else if** the path contains `generated` (c) or `models` (e), **then** label `@example/quality`.
6. **Default**: `@example/core`.

## Key Observations
- **CO05/H09**: `b AND f` → `@example/payments` confirmed.
- **CO05/H05**: `c AND d AND NOT f` → `@example/core` (contradicts earlier claims, resolved via condition 4).
- **CO05/H11**: `a AND c AND d AND NOT f` → `@example/core` (condition 4 overrides a).
- **CO05/H16**: `b AND c AND e` → `@example/quality` (condition 5 applies after b/f check).
- **CO05/H12**: `e AND NOT f` → `@example/core` (default applies after condition 5).
- **CO05/H19**: `a AND b AND d AND e AND f` → `@example/sdk-tooling` (condition 3 applies after a is false due to `b` and `f`).
