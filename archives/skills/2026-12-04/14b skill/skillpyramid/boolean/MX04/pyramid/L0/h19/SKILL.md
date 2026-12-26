---
name: MX-mx04-h19
description: |
  **Provisional Skill for Priority Assignment**
---

**Provisional Skill for Priority Assignment**  
When the sender is an executive **or** explicitly requests urgent action (conditions `e` or `f`), prioritize as **P1**. This is supported by **H19**, where both `e` and `f` were true, triggering P1.  

**Unresolved Alternatives**:  
- Cases where only `e` or only `f` is true (not tested here) may also map to P1.  
- If `a` and `b` (service failure + business impact) are true, P0 would apply, but this was not observed in H19.  
- The mapping of condition 3 (e.g., `d` and `e` or `f` and `b`) to P2 remains untested.  

**Instance-Specific Guidance**:  
- Explicit urgency (`f`) or executive sender (`e`) strongly indicates P1.  
- Always evaluate conditions in order: check for service failure + business impact first, then `e`/`f`, then other combinations.
