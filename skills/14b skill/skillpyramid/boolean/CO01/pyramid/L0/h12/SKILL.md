---
name: CO-co01-h12
description: |
  Skill: Payments Module Ownership
---

```markdown
# Skill: Payments Module Ownership

**Observation**: When a path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., condition **a** is true), the team is **@example/payments**. This is confirmed by trajectory **H12**, where the path `sdk/tests/payments/v1/...` triggered condition **a** and received correct feedback.

**Rule**:  
If the directory immediately after `sdk/src/` or `sdk/tests/` is **exactly** `payments`, assign **@example/payments**. This overrides other conditions (e.g., `generated`, `models`, or `.py` files) because **a** is evaluated first.

**Unresolved Alternatives**:  
- Paths in `sdk/src/` or `sdk/tests/` with non-`payments` directories (e.g., `sdk/src/auth/`) require checking subsequent conditions.  
- Files in `generated/`, `models/`, or `v2/` (conditions **c**, **d**, **e**) may map to other teams if **a** is false.  
- `.py` files (**f**) alone do not determine ownership unless paired with other facts.  

**Example**:  
`sdk/tests/payments/v1/...` → **@example/payments** (via **a**).  
`generated/models/file.py` → Check **c** and **e** if **a** is false.  
```
