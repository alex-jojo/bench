---
name: OD-od08-h03
description: |
  **Skill for Instance H03**
---

**Skill for Instance H03**  
If the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (fact **d**), then "Free shipping" is applied.  

**Observations:**  
- Fact **d** is true (CNY 218 subtotal).  
- All other facts (a, b, c, e, f) are false.  
- The correct label "Free shipping" aligns with fact **d** being the first true condition.  

**Unresolved Alternatives:**  
- The exact conditions (e.g., which combination of facts maps to "Free shipping") are not fully specified, but this case confirms that **d** triggers "Free shipping" when no higher-priority condition applies.  

**Instance-Specific Guidance:**  
Prioritize checking fact **d** (subtotal ≥ CNY 200) first. If true, apply "Free shipping" unless a higher-priority condition (not tested here) overrides it.
