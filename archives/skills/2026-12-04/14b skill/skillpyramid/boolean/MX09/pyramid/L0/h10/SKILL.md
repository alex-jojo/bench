---
name: MX-mx09-h10
description: |
  **Skill:**
---

**Skill:**  
When an email contains a stated deadline **and** an explicit request for urgent action (conditions d and f), prioritize as **P1**. This overrides lower-priority conditions like the absence of a workaround (c) or normal service status (a).  

**Observations:**  
- **Condition 2** applies: The email includes a deadline (d) and an explicit urgent request (f), triggering **P1**.  
- **Condition 1** (a) is false (no service failure).  
- **Condition 3** (d OR f) is also true, but **Condition 2** takes precedence in the evaluation order.  

**Unresolved Alternatives:**  
- The presence of a workaround (c) or normal business status (b) does not negate the urgency of a deadline + urgent request.  
- **Trajectory H10** confirms this rule: deadline + urgent action = P1, not P3.  

**Future Guidance:**  
Always check for **d AND f** (deadline + urgent request) first. If both are true, assign **P1** regardless of other factors.
