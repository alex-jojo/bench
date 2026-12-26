---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---
## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Rules
- **Condition 1**: If the path starts with `sdk/tests/` (b) and contains `generated` (c) or `models` (e) and ends with `.py` (f), label `@example/core`.
- **Condition 2**: If the path starts with `sdk/tests/` (b) and ends with `.py` (f) without `generated` or `models`, label `@example/sdk-tooling`.
- **Condition 3**: If the path starts with `sdk/tests/` (b) and does not end with `.py` (f), label `@example/quality`.
- **Condition 4**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (a), and the path contains `v2` (d) or `models` (e), label `@example/quality`.
- **Condition 5**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (a) and the file ends with `.py` (f), label `@example/quality`.
- **Condition 6**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (a) and the file does not end with `.py` (f), label `@example/payments`.
- **Condition 7**: If the file ends with `.py` (f) and none of the above conditions apply, label `@example/core`.
- **Default**: Label `@example/sdk-tooling`.

## Key Observations
- **CO12/H17**: Paths in `sdk/tests/payments/...` (a and b true) label `@example/payments` (Condition 6) when f is false, but `@example/quality` when d/e are present (Condition 4).
- **CO12/H08**: `sdk/tests/...` with f and e → `@example/core` (Condition 1).
- **CO12/H10**: `sdk/tests/...` with f but no e/c → `@example/sdk-tooling` (Condition 2).
- **CO12/H06**: a and f with d/e → `@example/quality` (Condition 5).
- **CO12/H15**: a with d/e and f false → `@example/quality` (Condition 4).
- **CO12/H01**: f without a/b → `@example/core` (Condition 7).