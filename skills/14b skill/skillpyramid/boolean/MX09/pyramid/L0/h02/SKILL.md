---
name: MX-mx09-h02
description: |
  **Provisional Skill for Future Cases**
---

**Provisional Skill for Future Cases**  
When an email includes a deadline (d) **and** the sender does not explicitly request urgent action (¬f), prioritize as **P1**. This applies even if the customer's work is blocked (b) and no workaround exists (c), as these do not override the deadline condition.  

**Observations from H02**:  
- **d** (deadline) is true (10/11 09:00).  
- **f** (urgent request) is false (sender says "follow the usual schedule").  
- **Condition 2** (d ∧ ¬f) is true → **P1**.  
- **Submitted P3** was incorrect, confirming that deadlines (even with business impact) require P1 unless an urgent request (f) is explicitly made.  

**Unresolved Alternatives**:  
- No evidence rules out that a **deadline + no urgent request** might sometimes map to P2 (e.g., if the deadline is distant). However, the policy explicitly prioritizes deadlines (d) as P1.  
- **Supporting Trajectory**: H02 (deadline + ¬f → P1).  

**Instance-Specific Guidance**:  
- **Always check for d and f** first. If d is present and f is absent, prioritize P1.  
- **Ignore b and c** unless a service failure (a) is also present (which would trigger P0).
