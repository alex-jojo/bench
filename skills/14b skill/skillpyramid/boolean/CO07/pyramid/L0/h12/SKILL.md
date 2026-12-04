---
name: CO-co07-h12
description: |
  Provisional Skill for File Ownership in This Instance
---

### Provisional Skill for File Ownership in This Instance

**Observations from Trajectory H12:**  
- The path `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` starts with `sdk/tests/` (fact **b** is true).  
- The filename ends with `.py` (fact **f** is true).  
- The correct label was `@example/core`.  

**Rule Derived:**  
If a file's path starts with `sdk/tests/` (fact **b**) **and** the filename ends with `.py` (fact **f**), then the file is owned by `@example/core`.  

**Unresolved Alternatives:**  
- The presence of `payments` in the path (fact **a**) does not override this rule in this case, suggesting that `sdk/tests/` files are prioritized for `@example/core` regardless of subdirectories.  
- No evidence yet confirms whether `@example/core` applies to all `sdk/tests/` files or only those with `.py` extensions.  

**Instance-Specific Guidance:**  
- Files in `sdk/tests/` with `.py` filenames are assigned to `@example/core`.  
- Other combinations (e.g., `sdk/src/`, `generated/`, `v2/`, `models/`) require further observations to clarify their mappings.  

**Supporting Trajectory ID:** H12.
