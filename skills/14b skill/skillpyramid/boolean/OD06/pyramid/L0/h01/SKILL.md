---
name: OD-od06-h01
description: |
  **Skill for Instance H01**
---

**Skill for Instance H01**  
If the order is placed via the app (`c`) **and** includes a store-brand item (`e`), then "Free shipping" applies. This is supported by trajectory H01, where both `c` and `e` were true, and the correct label was "Free shipping".  

**Unresolved Alternatives**  
- Other conditions (e.g., `a` with `d`, or `b` with `f`) are untested in this case and could map to other promotions.  
- The exact structure of the three conditions remains partially unknown, as only one condition was triggered here.  

**Instance-Specific Guidance**  
Prioritize checking for combinations of `c` (app) and `e` (store-brand item) first, as they directly map to "Free shipping" in this case.
