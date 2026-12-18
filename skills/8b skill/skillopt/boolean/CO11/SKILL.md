

## Ordered decisions
1. If (path starts with `sdk/src/payments/` OR `sdk/tests/payments/`) → @example/payments
2. If path starts with `sdk/tests/` → @example/quality
3. If (directory contains `generated` OR `v2` OR `models`) → @example/sdk-tooling
Default: If filename ends with `.py` → @example/core

## Dependencies
- `sdk/src/payments/`/`sdk/tests/payments/` → payments team
- `sdk/tests/` → quality team
- `generated`/`v2`/`models` → core team
- `.py` file → sdk-tooling team

## Exceptions
- `a` (payments directory) may default to @example/core if conflicting rules (e.g., Trajectory 3) apply
