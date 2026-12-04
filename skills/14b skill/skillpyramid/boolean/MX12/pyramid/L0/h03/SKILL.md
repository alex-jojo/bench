---
name: MX-mx12-h03
description: |
  **Provisional Skill for Future Cases**
---

**Provisional Skill for Future Cases**  
If an email reports a service failure (a), includes a deadline (d), and explicitly requests urgent action (f), but the customer's business is **not** affected (¬b), a workaround is available (¬c), and the sender is **not** an executive (¬e), assign **P2**.  

**Observations from H03**:  
- **a** (service failure), **d** (deadline), **f** (urgent request) are all true.  
- **b** (customer affected) and **c** (no workaround) are false.  
- **e** (executive sender) is false.  
- **P2** was correct, ruling out **P0** (requires a + b + ¬c), **P1** (requires a + ¬b + ¬c or e + f), and **P3** (default).  

**Unresolved Alternatives**:  
- The policy does not clarify whether **d** alone (without **a** or **f**) would trigger **P1** or **P2**.  
- The interaction between **d** and **f** (e.g., deadlines without urgency) remains ambiguous.  

**Instance-Specific Guidance**:  
Prioritize **P2** when **a**, **d**, and **f** are present **but** **b** and **c** are false. Avoid **P0** or **P1** unless **b** is true or **e** is true.
