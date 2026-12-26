---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## Rules
1. **Payments Module Priority**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a), immediately map to `@example/payments` without evaluating other conditions.
2. **Generated/Models/.py Priority**: If any directory component is `generated` (c) OR `v2` (d) OR `models` (e) AND the filename ends with `.py` (f), map to `@example/sdk-tooling`.
3. **Test Suite Handling**: If the path starts with `sdk/tests/` (condition b) but does not satisfy rule 1 or 2, map to `@example/quality` unless the filename ends with `.py` (f), in which case map to `@example/sdk-tooling`.
4. **Default**: All other paths map to `@example/core`.

## References
Consult a linked note when applicable to the current path.
