---
name: OD-od11-h03
description: |
  The example shows that when the three conditions (a and d, b and c, e and f) are all false, the promotion defaults to \"No promotion\". This is because:
---

The example shows that when the three conditions (a and d, b and c, e and f) are all false, the promotion defaults to "No promotion". This is because:

- **a and d**: First order (true) and subtotal ≥200 (false) → false  
- **b and c**: Member (false) and app (false) → false  
- **e and f**: Store-brand (false) and Saturday (true) → false  

All three conditions are false, so the default applies.  

**Skill**:  
If the three conditions (a and d, b and c, e and f) are all false, the promotion is **"No promotion"**.  

**Unresolved alternatives**:  
- The conditions may vary in structure across other instances.  
- The mapping of conditions to promotions (e.g., "Double points", "CNY 20 off", "Free shipping") is not explicitly defined in this example.  

**Instance-specific guidance**:  
In this case, the three conditions are combinations of two facts each, and all are false, leading to the default. Future cases may involve different condition structures or fact combinations.
