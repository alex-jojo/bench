---
name: MX-mx07-h13
description: |
  **Skill:** When an email contains a stated deadline (d) or explicitly requests urgent/immediate action (f), prioritize as P0. If the sender is an executive (e) or the customer's business is affected (b), prioritize as P1. If no workaround is available (c), prioritize as P2. Default to P3 otherwise.
---

**Skill:** When an email contains a stated deadline (d) or explicitly requests urgent/immediate action (f), prioritize as P0. If the sender is an executive (e) or the customer's business is affected (b), prioritize as P1. If no workaround is available (c), prioritize as P2. Default to P3 otherwise.  

**Observations:**  
- The email includes a deadline (d) and an explicit urgent request (f), triggering **P0**.  
- The sender is not an executive (e), and the customer's business is unaffected (¬b).  
- A workaround is available (¬c).  

**Unresolved Alternative:** If a deadline (d) is present without an urgent request (f), would it still qualify as P0? The example confirms that both d and f independently trigger P0, but the policy may prioritize d over f.  

**Guidance:** Prioritize P0 for any deadline or urgent request. Verify urgency explicitly stated (f) or near deadlines (d) before defaulting to lower priorities.
