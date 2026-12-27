---
name: MX-mx03-h11
description: |
  **Skill:**
---

**Skill:**  
If the email reports a service failure (a), the priority is **P0**. The sender's urgency (f) and customer impact (b) are secondary unless a is not met. However, in this case, **a is true**, so the priority is determined by the service failure.  

**Instance-Specific Guidance:**  
- **a (Service failure)** is explicitly confirmed in the email, triggering **P0**.  
- **c (No workaround)** is true but is subsumed by **a** (service failure).  
- **f (Urgent request)** is present, but **a** takes precedence.  

**Unresolved Alternative:**  
If the service failure is not explicitly stated (a is false), but the sender is an executive (e) and requests urgent action (f), the priority might default to **P0** via **e** or **f**. However, in this case, **a** is the valid condition.  

**Supporting Trajectory ID:** H11.
