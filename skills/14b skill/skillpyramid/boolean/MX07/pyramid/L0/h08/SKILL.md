---
name: MX-mx07-h08
description: |
  Skill Induction:
---

### Skill Induction:  
**When the customer's business is affected (b) and a deadline is specified (d), but no service failure (a) or urgent request (f), the priority is P1, not P2.**  

**Observations:**  
- **b** (customer's work blocked) is **true**.  
- **d** (deadline: 09:00 on November 10) is **true**.  
- **a** (service failure) is **false** (service is normal).  
- **f** (urgent action requested) is **false** (sender says to follow the usual schedule).  

**Key Rule:**  
The presence of **b** and **d** (but not **a** or **f**) triggers **P1**, not **P2**. This overrides the sender’s executive status (**e**) because the conditions prioritize **b** and **d** over **e** in the ordered evaluation.  

**Unresolved Alternatives:**  
- If **a** were true (service failure), the priority would be **P0**.  
- If **f** were true (urgent request), the priority would be **P0**.  

**Trajectory ID:** H08.
