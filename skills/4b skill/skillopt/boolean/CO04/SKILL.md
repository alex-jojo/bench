

If a is true, label is @example/payments
If b is true, label is @example/sdk-tooling
If c is true, label is @example/sdk-tooling
If d is true, label is @example/sdk-tooling
If e is true, label is @example/core
Default: @example/quality

a = The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. Both `sdk/src/payments/` and `sdk/tests/payments/` satisfy a. Determine the module from this directory alone. Ignore the filename, the file's business purpose, and any later directory named `payments`.
b = The path starts with `sdk/tests/`
c = A directory component is exactly `generated`
d = A directory component is exactly `v2`
e = A directory component is exactly `models`

### Rule: Payments Directory
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, then label is `@example/payments`.

### Rule: Tests Path
If the path starts with `sdk/tests/`, then label is `@example/payments`.

### Rule: Generated Directory
If any directory component is exactly `generated`, then label is `@example/sdk-tooling`.

### Rule: Default
If all previous conditions fail, label is `@example/quality`.
