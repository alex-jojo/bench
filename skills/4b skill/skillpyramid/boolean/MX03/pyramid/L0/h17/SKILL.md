---
name: MX-mx03-h17
description: |
  **Skill:**
---

**Skill:**  
If the email states a deadline (d), the priority is **P1**. If the sender explicitly asks for urgent action (f), the priority is **P2**. If the email reports a service failure (a), customer business is affected (b), or no workaround is available (c), the priority is **P0**. Otherwise, the priority is **P3**.  

**Unresolved Alternative:**  
If a deadline (d) and urgent action (f) both exist, the deadline (d) takes precedence over urgent action (f) due to the order of conditions.  

**Instance-Specific Guidance:**  
- **Deadline (d):** Always triggers **P1** if true, regardless of other factors.  
- **Urgent action (f):** Only applies if no higher-priority condition (like d) is met.  
- **Service failure (a), customer impact (b), or no workaround (c):** Directly map to **P0**.  

**Supporting Trajectory:**  
- **H17:** Deadline (d) was true, leading to **P1**.  
- **Other cases:** If a deadline is present, **P1** is applied; if urgent action (f) is present but no deadline, **P2** is applied.
