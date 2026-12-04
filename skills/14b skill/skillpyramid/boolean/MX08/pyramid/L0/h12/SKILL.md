---
name: MX-mx08-h12
description: |
  **Skill:**
---

**Skill:**  
When evaluating email priority, prioritize **P0** if **(d AND e)** is true, even if the sender requests "usual schedule" (f is false). This overrides other factors like b (customer impact) or c (workaround availability).  

**Observations from H12:**  
- **d (deadline)** and **e (executive sender)** are both true, triggering **Condition 1** → **P0**.  
- The sender's request to "follow the usual schedule" does not negate **d AND e**, which are sufficient for P0.  
- **Unresolved alternative:** Could **Condition 2** (e.g., b AND c) ever override **Condition 1**? Not in this case, as **Condition 1** is evaluated first.  

**Instance-specific guidance:**  
- Always check **(d AND e)** first. If true, label **P0** regardless of other factors.  
- **Avoid** assuming "usual schedule" negates urgency if **d AND e** are present.  

**Supporting trajectory ID:** H12.
