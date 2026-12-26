---
name: CO-co08-h10
description: |
  Skill for Path-Based Team Assignment
---

```markdown
# Skill for Path-Based Team Assignment

**Observation**:  
For paths starting with `sdk/tests/payments/`, **condition a** is true (directory immediately after `sdk/tests/` is `payments`). This maps to **@example/payments**.  

**Key Rule**:  
- If the path starts with `sdk/tests/payments/`, the file belongs to **@example/payments** (condition a).  
- Other conditions (like `b` for `sdk/tests/` or `c/d/e/f` for generated/v2/models/.py) are irrelevant if condition a is true.  

**Example**:  
- `sdk/tests/payments/v1/custom/models/test_refund.py` → **@example/payments** (not @example/quality).  

**Unresolved Alternative**:  
- If a path starts with `sdk/src/payments/` (not `tests`), does it still map to @example/payments? (Not tested in this trajectory.)  
- What if a path satisfies multiple conditions (e.g., `sdk/tests/payments/models/file.py`)? (Condition a takes precedence.)  

**Default**:  
- If none of the conditions apply, default to **@example/core**.  
```
