---
name: HT-ht04-h11
description: |
  **Skill for Future Cases**
---

**Skill for Future Cases**  
When the lead guest is visiting the city for the first time (`e = true`), has at least two travelers (`f = true`), and the booking covers three consecutive nights with arrival at or after 22:00 on the check-in date (`c = true` and `d = true`), **Yunbo Hotel** is the correct choice.  

**Observations from Trajectory H11**:  
- The conditions `e`, `f`, `c`, and `d` are all true in this case.  
- The submitted label "Hechuan Hotel" was incorrect, ruling it out for this combination of facts.  
- The correct mapping must align with the ordered conditions that prioritize `e`, `f`, and `d` (first-time visit, group size, and late-night arrival).  

**Unresolved Alternatives**:  
- The exact order of conditions and their mappings to hotels remains partially ambiguous.  
- Other combinations (e.g., `c AND d` alone) may apply in different scenarios but are not confirmed here.  

**Instance-Specific Guidance**:  
For trips with `e = true`, `f = true`, and `d = true`, prioritize **Yunbo Hotel** unless contradicted by other explicit conditions.
