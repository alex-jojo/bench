---
name: HT-ht04-h02
description: |
  **Skill:**
---

**Skill:**  
When the lead guest arrives by intercity train (condition **b = true**), the required hotel is **Qinglan Hotel**.  

**Observations:**  
- In the example, the lead guest arrived by train (**b = true**), and the correct hotel was **Qinglan Hotel**.  
- The first true condition among the evaluated three (likely **b**) determined the selection, as **a = false** (meeting at 09:10) and **d = true** (arrival after 22:00) were also true but **b** was prioritized in the ordered conditions.  
- The skill rules out **Songting Hotel** (linked to **a**) and **Yunbo Hotel** (linked to **b** in some scenarios) but confirms **Qinglan Hotel** as the correct choice when **b** is true.  

**Unresolved Alternatives:**  
- If **d** (arrival after 22:00) were the first true condition, **Qinglan Hotel** might also be selected, but the example’s feedback confirms **b** as the decisive factor.  
- The exact mapping of conditions to hotels remains implicit, but **b** is strongly tied to **Qinglan Hotel** in this case.  

**Guidance:**  
Prioritize **b** (train arrival) as the primary condition for selecting **Qinglan Hotel**. If **b** is true, select it regardless of other conditions. If **b** is false, evaluate subsequent conditions (e.g., **d**, **c**, etc.).
