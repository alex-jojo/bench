---
name: CO-co07-h11
description: |
  Skill:
---

### Skill:  
**If the path starts with `sdk/tests/` and contains any of `generated`, `v2`, or `models` in its directory structure, label `@example/core`. Otherwise, if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, label `@example/payments`. If the filename ends with `.py`, label `@example/sdk-tooling`. Default to `@example/quality`.**

**Observations from H11**:  
- The path `sdk/tests/payments/v2/generated/...` satisfies `b` (starts with `sdk/tests/`) and `c`/`d` (contains `generated` and `v2`).  
- This confirms the rule: `b AND (c OR d OR e)` → `@example/core`.  

**Unresolved Alternatives**:  
- Paths that satisfy both `a` (e.g., `sdk/src/payments/...`) and `b` with `c/d/e` would still prioritize `b` due to evaluation order.  
- The role of `f` (`.py` files) and the default (`@example/quality`) remains untested in this example.  

**Instance-Specific Guidance**:  
- Focus on the presence of `generated`, `v2`, or `models` in `sdk/tests/` paths for `@example/core`.  
- Verify if `a` or `f` conditions override this in other cases.
