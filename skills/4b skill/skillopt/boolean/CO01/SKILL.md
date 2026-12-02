

Evaluate conditions in strict order: a → b → c. Use the first true condition; if all false, apply default.

For condition b, check if path starts with `sdk/tests/`. For c/d/e, search any directory depth for exact component matches.

If the path starts with `sdk/tests/`, then the team is `@example/quality`.

If the directory immediately after `sdk/src/` is `payments`, then the team is `@example/payments`.
