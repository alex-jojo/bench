---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Split path into components. 2. Check a: if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → @example/payments. 3. Check b: if path starts with `sdk/tests/` → @example/quality. 4. Check c/d/e: any directory component is `generated`, `v2`, or `models` → @example/sdk-tooling. 5. Check f: if filename ends with `.py` → @example/core. 6. Default: @example/core.

## Repository Evidence
Use observations from this repository to guide the choice.

Split path on `/`. Last component is filename.

a = Directory after `sdk/src/` or `sdk/tests/` is exactly `payments`

b = Path starts with `sdk/tests/`

c = Any directory component is `generated`
d = Any directory component is `v2`
e = Any directory component is `models`
f = Filename ends with `.py`

Evaluate conditions in this order: a (payments directory) > b (sdk/tests/) > c/d/e (generated/v2/models) > f (.py). For a, directory must be exactly `payments`. For c/d/e, check all depths. Default: @example/core.

## References
Consult a linked note when applicable to the current path.
