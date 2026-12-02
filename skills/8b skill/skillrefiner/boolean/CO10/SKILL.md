name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.


### Conditions
1. If the path starts with `sdk/tests/` (condition b), assign to @example/quality. This overrides all other conditions.
2. Else, if any directory component is `generated`, `v2`, or `models` (conditions c/d/e), assign to @example/sdk-tooling.
3. Else, if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), assign to @example/payments.
4. Else, if the filename ends with `.py` (condition f), assign to @example/core.
5. Default: @example/core


### Priority Rules
- Condition b (sdk/tests/) is evaluated first and cannot be overridden by other conditions.
- Conditions c/d/e are evaluated after b but before a.
- Condition a (payments directory) is evaluated only if none of the prior conditions apply.
- Condition f (filename) is the final check before defaulting.