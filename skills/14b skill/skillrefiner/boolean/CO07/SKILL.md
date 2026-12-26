---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---
## Routing Procedure
Evaluate path components in this order:

1. **If** the path starts with `sdk/tests/` **AND** contains `models` (fact e) → label `@example/payments` (resolves CO07/H03, H08)
2. **If** the path starts with `sdk/tests/` **AND** filename ends with `.py` (fact f) → label `@example/quality` (resolves CO07/H02, H14)
3. **If** the path starts with `sdk/tests/` **AND** contains `generated` (c), `v2` (d), or `models` (e) **AND** filename ends with `.py` (f) → label `@example/core` (resolves CO07/H07, H12)
4. **If** the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (fact a) **AND** filename ends with `.py` (f) → label `@example/payments` (resolves CO07/H01, H09, H10)
5. **If** the path contains `generated` (c), `v2` (d), or `models` (e) **AND** filename ends with `.py` (f) → label `@example/quality` (resolves CO07/H07, H13)
6. **Default** → label `@example/sdk-tooling` (resolves CO07/H18, H20)

## Key Observations
- **CO07/H03, H08**: `b AND e` overrides `b` alone for payments team
- **CO07/H02, H14**: `b AND f` maps to quality, not core
- **CO07/H10, H17**: `a` takes precedence over `c`/`d`/`e` in test paths
- **CO07/H12**: `b AND f` maps to core when no `e` is present
- **CO07/H13**: `c`/`d`/`e` in non-test paths map to quality if `f` is true
- **CO07/H20**: `b` alone (without `e` or `f`) maps to core