---
name: MX-mx08-h19
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the email contains both a service failure (a) **and** the customer's business is affected (b), prioritize as P0. If not, check if there's no workaround (c) **or** a deadline is stated (d) — if either is true, prioritize as P1. If neither, check if the sender is an executive (e) **or** explicitly requests urgent action (f) — if either is true, prioritize as P2. Default to P3 otherwise.  

**Observations from H19:**  
- (a AND b) is false (a is false).  
- (c OR d) is false (both are false).  
- (e OR f) is true (f is true).  
- Thus, P2 is applied.  

**Unresolved Alternatives:**  
- The mapping of (e OR f) → P2 might conflict with scenarios where (e OR f) is true but the issue is minor. Further data is needed to confirm this rule.  
- Default (P3) applies only when none of the conditions are met, which may include cases with low urgency.  

**Cited Trajectory:** H19.
