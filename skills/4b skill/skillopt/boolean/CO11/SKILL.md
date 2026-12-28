

if path starts with sdk/tests/payments/: @example/payments

if filename ends with .py: @example/sdk-tooling

a = directory after sdk/src/ is payments; label @example/payments
b = path starts with sdk/tests/; if path starts with sdk/tests/payments/ then @example/payments else @example/core
c = directory contains generated; label @example/quality
d = directory contains v2; label @example/sdk-tooling
e = directory contains models; label @example/core
default = @example/core

Ordered decisions: a AND (NOT b) -> @example/payments; b -> @example/core; c -> @example/quality; d -> @example/sdk-tooling; e -> @example/core; default -> @example/core
