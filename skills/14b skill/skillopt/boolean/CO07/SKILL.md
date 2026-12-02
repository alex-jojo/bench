

## Critical Rule: Condition a Priority
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, **always** select `@example/payments` as the team. This takes precedence over all other path components (e.g., `generated`, `v2`, `models`, file extensions).

## Evaluation Order Clarification
Evaluate condition a **before** considering any other conditions (b, c, d, e, f). If condition a is true, no further evaluation is needed. This ensures paths like `sdk/tests/payments/...` are unambiguously assigned to `@example/payments`.

## Condition-to-Label Mapping

Evaluate conditions in order. The first true condition determines the label:

1. **Condition a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) → `@example/payments`
2. **Condition b** (path starts with `sdk/tests/`) → `@example/sdk-tooling`
3. **Condition (c OR d OR e) AND f** (generated/v2/models directory + .py file) → `@example/quality`

Default if no conditions match: `@example/core`

## Evaluation Order Rules

- Always evaluate conditions **in sequence**: a → b → (c/d/e + f)
- Stop at the **first true condition**
- Do not re-evaluate earlier conditions after a match
- Only use the default if **all conditions are false**
