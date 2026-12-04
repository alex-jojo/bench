

## Condition-to-Label Mapping

- **@example/payments**: When condition **a** is true (directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`)
- **@example/sdk-tooling**: When condition **b** is true (path starts with `sdk/tests/`) and condition **a** is false
- **@example/core**: When any of **c**, **d**, or **e** are true (generated/v2/models directories present)
- **@example/quality**: Default fallback when no conditions are met

## Evaluation Priority Rules

1. Always evaluate conditions in this strict order: **a → b → (c OR d OR e)**
2. Stop evaluation immediately when the first true condition is found
3. Only apply the default label if **all** conditions (a, b, c/d/e) are false

## Path Interpretation Rules

1. **SDK Tests Payments Rule**: If the path starts with `sdk/tests/` and the next directory is `payments`, assign `@example/payments`.

2. **Generated/V2/Models Rule**: If the path contains any of the directories `generated`, `v2`, or `models` at any depth:
   - And the filename ends with `.py`, assign `@example/core`.
   - Else, assign `@example/sdk-tooling`.

3. **Default Rule**: If none of the above conditions are met, assign `@example/quality`.
