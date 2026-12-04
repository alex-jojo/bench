---
name: CO-co05-h08
description: |
  Skill for Path Labeling
---

```markdown
# Skill for Path Labeling

**Observation**: The path `sdk/tests/orders/v1/custom/models/test_dispatch.py` was correctly labeled `@example/core`. This path starts with `sdk/tests/` (condition **b**), but the label is **core** (the default), indicating that **b** does not directly map to **core** in this instance. Instead, the absence of **a** (directory after `sdk/tests/` is not `payments`) and the presence of **d**, **e**, and **f** (directory components `v1`, `models` and filename ending in `.py`) suggest that **core** is the fallback for test-related files not explicitly tied to `payments`.

**Provisional Rule**:  
If the path starts with `sdk/tests/` **and** the immediate directory after `sdk/tests/` is not `payments`, the label defaults to `@example/core`. This aligns with the example where `sdk/tests/orders/...` falls under **core** despite containing test files.

**Unresolved Alternatives**:  
- It is unclear if conditions involving `generated` (**c**) or other combinations (e.g., `models` + `.py`) override this rule.  
- The role of `v1` (**d**) and `models` (**e**) in labeling remains untested in this example.  

**Instance-Specific Guidance**:  
Prioritize `@example/core` for test files in `sdk/tests/` unless explicitly tied to `payments` (via **a**) or other conditions (e.g., `generated` files).  
```
