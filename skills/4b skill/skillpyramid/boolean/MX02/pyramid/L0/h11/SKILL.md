---
name: MX-mx02-h11
description: |
  **Skill:**
---

**Skill:**  
If the email reports a service failure (`a`), the priority is **P0**. However, if `a` is false, the priority depends on whether `(b AND c) OR d` (service failure impact + no workaround or deadline) or `e OR f` (executive sender or urgent request) is true. If none apply, the default is **P3**.  

**Instance-Specific Guidance:**  
- **`a` (service failure)** is the highest priority trigger. In this case, the email explicitly reports a service failure (`a` is true), so the priority is **P0**.  
- **`b` (customer’s business is affected)** and **`c` (no workaround)** are part of a secondary condition `(b AND c) OR d`, which would also elevate priority to **P0** if true.  
- **`f` (urgent request)** overrides the default if true, but in this case, `a` is the first true condition.  

**Unresolved Alternatives:**  
- If `a` is true but `(b AND c) OR d` is also true, the priority remains **P0** (as `a` is checked first).  
- If `a` is false but `f` is true (e.g., an urgent request without a service failure), the priority would be **P1** or **P2** depending on the secondary conditions.  

**Trajectory ID:** H11
