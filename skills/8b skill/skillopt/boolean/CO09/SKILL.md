

## Ordered Decisions
1. If (path starts with `sdk/tests/`) → @example/quality
2. If (directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`) → @example/payments
3. If (any directory component is `generated`, `v2`, or `models`) → @example/sdk-tooling
4. Else if (filename ends with `.py`) → @example/core

## Dependencies
- `sdk/tests/` prefix → @example/quality
- `payments` directory → @example/payments
- `generated`, `v2`, or `models` directory → @example/sdk-tooling
- `.py` filename → @example/core

## Conditions
- a: directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
- b: path starts with `sdk/tests/`
- c: any directory component is exactly `generated`
- d: any directory component is exactly `v2`
- e: any directory component is exactly `models`
- f: filename ends with `.py`

## Selection Logic
- If b → @example/quality
- Else if a → @example/payments
- Else if (c OR d OR e) → @example/sdk-tooling
- Else → @example/core
