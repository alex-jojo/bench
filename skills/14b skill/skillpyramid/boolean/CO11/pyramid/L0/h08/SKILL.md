---
name: CO-co11-h08
description: |
  Skill:
---

### Skill:  
If the path starts with `sdk/tests/payments` or `sdk/src/payments`, the file belongs to **@example/payments**, regardless of deeper directory components like `models`, `v1`, or `generated`.  

**Supporting trajectory**: H08 confirms this, as `sdk/tests/payments/...` triggered the correct label `@example/payments`.  

**Unresolved alternatives**:  
- Could a file in `sdk/src/payments/generated/models/...` still belong to `@example/payments`? (Yes, per rule a.)  
- What if a file in `sdk/src/payments/` is a test file (e.g., `.test.ts`)? (Still `@example/payments`, as rule a overrides other factors.)  

**Instance-specific guidance**: Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) over conditions **c**, **d**, or **e**.
