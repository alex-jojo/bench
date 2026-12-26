

## Ownership Condition Rules

Evaluate these conditions in order:
1. If **a** is true (directory after `sdk/src/` or `sdk/tests/` is exactly `payments`), assign `@example/payments`
2. If **b** is true (path starts with `sdk/tests/`), assign `@example/quality`
3. If any of **c**, **d**, or **e** are true (contains `generated`, `v2`, or `models` in any directory depth), assign `@example/sdk-tooling`
4. Default to `@example/core` if none apply

## Critical Condition Priority Rule
When evaluating conditions, **condition a takes absolute precedence** if satisfied. If the path contains `sdk/src/payments/` or `sdk/tests/payments/` as the immediate directory after `sdk/src/` or `sdk/tests/`, **no further conditions (b, c, d, e) should be evaluated**. The team is determined solely by the 'payments' directory in this context, regardless of later path components or file extensions.

## Path Evaluation Boundary
For condition 'a', **stop evaluation immediately** once `sdk/src/payments/` or `sdk/tests/payments/` is confirmed. Do not consider subsequent directories (e.g., 'v2', 'custom', etc.) or file extensions (e.g., '.ts', '.py') when this condition is met. These elements are explicitly instructed to be ignored per the task rules.

## Label Mapping Rules
- `@example/payments`: Only when condition a is true
- `@example/quality`: Only when condition b is true
- `@example/sdk-tooling`: When generated/v2/models directories are present (conditions c/d/e) after a and b are false
- `@example/core`: Default when no conditions match
