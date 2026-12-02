---
name: MX-mx03-h17
description: |
  **Skill:**
---

**Skill:**  
The priority is determined by the first true condition in the order: a (service failure), b (customer affected), c (no workaround), d (deadline), e (executive), f (urgent request). If none are true, the default is P3. Deadlines (d) and urgent requests (f) map to P1, while service failures, customer impact, or no workaround map to P0.  

**Instance-Specific Guidance:**  
- **Deadline (d):** Always elevates priority to P1, even if other conditions are false.  
- **Urgent request (f):** Maps to P1 if no higher-priority condition is true.  
- **Default (P3):** Applies only when no conditions (a–f) are met.  

**Unresolved Alternative:**  
If a deadline (d) and urgent request (f) co-occur, the priority is P1, but the exact mapping between d/f and P1 remains untested in other cases.  

**Example:**  
In the provided email, d (deadline) is true, so the priority is P1.
