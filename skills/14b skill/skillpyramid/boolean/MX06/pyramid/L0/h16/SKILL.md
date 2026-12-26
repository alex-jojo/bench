---
name: MX-mx06-h16
description: |
  **Skill for Future Cases**
---

**Skill for Future Cases**  
- **Observation**: When an email includes a stated deadline (d) **and** the sender is an executive (e), the priority is determined by the deadline condition (d) first, not by the sender's role (e).  
- **Evidence**: In this case, the deadline (d) was explicitly stated, triggering **Condition 2 (d OR f)**, which maps to **P1**. The sender being an executive (e) is irrelevant here because **Condition 2** is evaluated before **Condition 3**.  
- **Unresolved Alternatives**: If the deadline were removed and the sender were an executive, **Condition 3** would apply (P2). However, the presence of a deadline (d) always overrides this.  
- **Supporting Trajectory ID**: H16.  

**Instance-Specific Guidance**:  
- Always check for a deadline (d) or urgent request (f) first. If either is true, assign **P1**.  
- Only escalate to **P2** if the sender is an executive **and** no deadline/urgent request is present.  
- **P3** is the default only when none of the conditions apply.
