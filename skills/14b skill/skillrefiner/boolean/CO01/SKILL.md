---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---
## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Rules
- **Condition 1**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (fact a), assign `@example/payments`. This takes precedence over all other conditions.
- **Condition 2**: If the path starts with `sdk/tests/` (fact b), check:
  - If `generated` (c) and `models` (e) are both present **and** the filename ends with `.py` (f), assign `@example/sdk-tooling`.
  - Otherwise, assign `@example/quality`.
- **Condition 3**: If any directory component is `generated` (c), `v2` (d), or `models` (e) **and** the filename ends with `.py` (f), assign `@example/sdk-tooling`.
- **Default**: If none of the above apply, assign `@example/core`.

## Key Observations
- **Trace H07/H12**: Paths like `sdk/tests/payments/...` trigger condition 1 (a) and override condition 2 (b).
- **Trace H13**: `sdk/tests/orders/v2/generated/models/test_dispatch.py` triggers condition 2 (b) with c, e, and f → `@example/sdk-tooling`.
- **Trace H05**: `sdk/tests/orders/.../models/test_dispatch.py` triggers condition 2 (b) but lacks c → `@example/quality` (conflict: feedback shows `@example/core`).
- **Trace H02/H15**: When a is true, c/d/e do not override it (e.g., `sdk/src/payments/v2/generated/...` → `@example/payments`).
- **Trace H10/H16**: Presence of c, d, or e alone (without f) → `@example/core`.
