

Ordered decisions:
1. If a (directory after 'sdk/src/' or 'sdk/tests/' is exactly 'payments') → @example/payments
2. Else if b (path starts with 'sdk/tests/') → @example/quality
3. Else if (c OR d OR e OR f) (generated, v2, models, or filename ends with .py) → @example/core
Default: @example/core

Dependencies: condition a requires directory after 'sdk/src/' or 'sdk/tests/' is exactly 'payments'; condition b requires path starts with 'sdk/tests/'; condition c, d, e are directory components matching generated, v2, or models at any depth; condition f requires filename ends with .py
