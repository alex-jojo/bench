---
name: MX-mx09-h04
description: |
  **Skill for Future Cases:**
---

**Skill for Future Cases:**
- **Observation:** When an email explicitly requests urgent action (f is true), even without a service failure (a) or business impact (b), the priority should be **P0**.  
- **Evidence:** In this case, the sender used "This is urgent. Please act immediately..." (f = true), triggering **Condition 2 (d OR f)** and overriding the default P3.  
- **Unresolved Alternatives:** If the sender had not requested urgency (f = false) and no deadline (d = false), the default P3 would apply. However, urgency explicitly stated (f) always elevates priority to P0.  
- **Supporting Trajectory ID:** H04.  

**Instance-Specific Guidance:**  
Always prioritize **P0** if the sender explicitly demands urgent action (f = true), regardless of other factors.
