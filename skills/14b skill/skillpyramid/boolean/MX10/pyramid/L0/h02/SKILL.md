---
name: MX-mx10-h02
description: |
  Provisional Skill for Future Cases
---

### Provisional Skill for Future Cases
**When an email explicitly requests urgent action (f) and includes a deadline (d), prioritize as P0.**  
- **Supporting Trajectory:** H02  
- **Observations:**  
  - The email explicitly states "This is urgent. Please act immediately..." (f = true).  
  - A deadline is specified ("delivery must be completed by 09:00 on November 10") (d = true).  
  - These facts trigger the highest urgency (P0), overriding other conditions like the absence of service failure (a = false) or customer impact (b = false).  
- **Unresolved Alternatives:**  
  - If the deadline is not imminent or the urgency is ambiguous, P1 or P2 may apply.  
  - The mapping of conditions to labels (e.g., f → P0, d → P1) remains untested in this case.  

**Instance-Specific Guidance:**  
- Treat explicit urgency (f) and deadlines (d) as strong indicators for P0 unless contradicted by explicit policy exceptions (e.g., sender role, workaround availability).  
- Default to P3 only if none of the urgency-related conditions (a, d, f) are met.
