

Ordered decisions:
1. If a (directory after sdk/src or sdk/tests is payments) → @example/payments
2. If (c OR d OR e) (any directory is generated/v2/models) → @example/sdk-tooling
3. If b (path starts with sdk/tests) → @example/quality
Default: @example/core

Ordered decisions: if a then @example/payments; else if (c OR d OR e) then @example/sdk-tooling; else if b then @example/quality; default @example/core
