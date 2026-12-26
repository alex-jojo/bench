---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository using strict evaluation order.

## Routing Procedure
Evaluate conditions in this specific order:
1. If path starts with `sdk/src/payments/` or `sdk/tests/payments/` (a), assign @example/payments immediately
2. If any directory component is `generated` (c), assign @example/core immediately
3. If path starts with `sdk/tests/` (b), assign @example/quality
4. Default to @example/core

## Special Rules
- Paths containing `generated` override all other conditions
- `sdk/tests/payments/` paths take precedence over any nested directory structure
- If filename does not end with `.py`, use default @example/core

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.
