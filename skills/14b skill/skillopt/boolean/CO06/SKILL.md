

Ordered Decision Rule: 1. If a (directory after `sdk/src/` or `sdk/tests/` is `payments`) → @example/payments. 2. Else if b (path starts with `sdk/tests/`) → @example/sdk-tooling. 3. Else if (e AND f) (models directory and .py file) → @example/quality. 4. Else if any of c, d, or e (generated, v2, models in any depth) → @example/core. Default: @example/core.

Dependency Rule: To apply a, check the directory immediately after `sdk/src/` or `sdk/tests/`. For (e AND f), confirm a models directory and .py filename.

Exceptions and Overrides: - The 'v2' directory in Patch 1 is subsumed by Rule 4 (generated/v2/models → core) and not explicitly overridden. - The 'payments' → @example/quality rule from Patch 3 is rejected due to contradiction with the task's explicit condition 'a' and higher support for @example/payments.
