---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---
## Routing Procedure
Evaluate conditions in order and apply the first matching rule. If no conditions match, use the default.

## Conditions and Actions
1. If (a AND f): label is @example/payments
   - a: directory after `sdk/src/` or `sdk/tests/` is `payments`
   - f: filename ends with `.py`
2. If (a AND NOT f): label is @example/quality
3. If (b AND (c OR d OR e)): label is @example/sdk-tooling
   - b: path starts with `sdk/tests/`
   - c: directory contains `generated`
   - d: directory contains `v2`
   - e: directory contains `models`
4. If (b): label is @example/quality
5. If (c OR d OR e) AND f: label is @example/core
6. Default: @example/core

## Key Observations
- CO03/H09: (c AND d) with a overrides to @example/payments
- CO03/H10: (a AND c AND e AND f) maps to @example/core
- CO03/H18: (e AND f) maps to @example/core
- CO03/H19: (b AND c AND d) maps to @example/sdk-tooling
- CO03/H02: (a AND NOT f) maps to @example/quality
- CO03/H08: (a AND f) maps to @example/payments
- CO03/H11: (b AND a) maps to @example/sdk-tooling
- CO03/H15: (b AND NOT (c OR d OR e)) maps to @example/quality
- CO03/H12: (e AND NOT f) maps to @example/quality
- CO03/H16: (c AND d) maps to @example/payments
- CO03/H17: (e AND NOT f) maps to @example/quality
- CO03/H03: (b AND NOT (c OR d OR e)) maps to @example/quality