---
name: HT-ht11-h18
description: |
  **Skill Induction:**
---

**Skill Induction:**  
When the lead guest uses a train (b) and the stay spans three consecutive nights (c), select the hotel associated with this condition. In this case, the first true condition is **b AND c**, which maps to **Yunbo Hotel** (not Songting). The submitted label (Songting) was incorrect because the conditions prioritize **b AND c** over other factors like late arrival (d) or default options.  

**Unresolved Alternatives:**  
While **b AND c** is true, the possibility that **d** (arrival after 22:00) might also apply is untested in this instance. However, the evaluation order ensures **b AND c** takes precedence.  

**Instance-Specific Guidance:**  
Always prioritize **b AND c** when both are true, as this combination overrides other conditions. Verify the mapping of conditions to labels to avoid misselection (e.g., Songting is not the correct label here).
