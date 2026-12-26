---
name: HT-ht04-h18
description: |
  **Skill for Instance H18**
---

**Skill for Instance H18**  
If the lead guest arrives via **train** (condition **b**), select **Hechuan Hotel**.  

**Observations**:  
- The lead guest used a **high-speed train** (b = true).  
- Arrival was after 22:00 (d = true), and the stay was three consecutive nights (c = true), but **b** was evaluated first and triggered the selection.  
- The **first true condition** (b) determined the label, overriding other conditions (c, d).  

**Unresolved Alternatives**:  
- No evidence rules out other conditions (e.g., c or d) mapping to other hotels in different scenarios.  
- This example confirms **b → Hechuan Hotel**, but further data is needed to establish mappings for other conditions.  

**Supporting Trajectory**: H18 (correct submission).
