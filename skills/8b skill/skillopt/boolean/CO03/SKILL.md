

Ordered decisions: (c OR d OR e) -> @example/sdk-tooling, b -> @example/quality, a -> @example/payments, default -> @example/core

Selection: @example/sdk-tooling if (c OR d OR e), @example/quality if b, @example/payments if a, default @example/core

Dependencies: a = directory after sdk/src or sdk/tests is payments, b = path starts with sdk/tests, c = directory component is generated, d = directory component is v2, e = directory component is models

State transitions: Evaluate conditions in order; first true condition determines label; default to @example/core if all conditions false
