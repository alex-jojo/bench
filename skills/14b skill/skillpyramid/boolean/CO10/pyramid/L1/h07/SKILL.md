---
name: CO-co10-h07
description: |
  Skill: Path to Team Assignment with shared payment check
---

### Skill: Path to Team Assignment

**Observation**: When a path starts with `sdk/tests/payments/...` (e.g., `sdk/tests/payments/v2/custom/models/test_refund.py`), **condition a** is satisfied, and the team is determined solely by the `payments` directory. Other components like `v2`, `models`, or `.py` filenames are irrelevant. 

**Rule**:  
[reuse skill: check-immediate-payments-directory | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: @example/payments assignment]

**Unresolved Alternative**:  
The presence of `v2` or `models` might suggest a different team (e.g., `@example/core` or `@example/sdk-tooling`), but **condition a** explicitly takes precedence. This is confirmed by the feedback on H07, where `@example/sdk-tooling` was incorrect despite `v2/models` in the path.

**Example**:  
- `sdk/tests/payments/v2/models/test_refund.py` → **@example/payments**  
- `sdk/src/payments/models/refund.py` → **@example/payments**  
- `sdk/tests/generic/v2/models/file.py` → **@example/core** (if condition a is not met).  

**Caveat**:  
Always check for `payments` immediately after `sdk/src/` or `sdk/tests/` first. If found, no further analysis is needed.
