---
name: MX-mx08-h20
description: |
  Provisional Skill for Priority Assignment
---

### Provisional Skill for Priority Assignment

**Observation:**  
When an email contains **all three** of the following:  
- A service failure (a),  
- Customer business affected (b),  
- No workaround available (c),  
**then the priority is P0**, regardless of deadlines or sender role.  

**Evidence from H20:**  
- **a (service failure)**: Confirmed by "internal processing service has failed".  
- **b (business affected)**: "Customer has confirmed their work is blocked".  
- **c (no workaround)**: "No workaround available for this request".  

**Why P0, not P1:**  
The combination of **a AND b AND c** triggers the first condition (highest priority). The deadline (d) and "follow usual schedule" (f is false) are irrelevant here.  

**Unresolved Alternative:**  
If a deadline (d) is **far in the future**, it might lower priority, but in H20, the deadline is **imminent** (next day at 09:00), which reinforces urgency.  

**Instance-Specific Guidance:**  
Always check if **a, b, and c** are all true first. If so, assign **P0** immediately. Deadlines and sender roles only matter if the initial trio is false.  

**Trajectory ID:** H20.
