---
name: MX-mx11-h06
description: |
  **Skill:**
---

**Skill:**  
When evaluating email priority, prioritize **P0** if the email reports a service failure (a), the customer's business is affected (b), and no workaround is available (c) **all together**. This combination overrides deadlines (d) and sender status (e/f) because the critical failure directly blocks operations. If the sender is not an executive (e is false) and does not explicitly request urgency (f is false), deadlines (d) alone do not justify higher priority than P2.  

**Observations from H06:**  
- a (service failure), b (blocked business), and c (no workaround) are **all true** → Triggers **P0**.  
- d (deadline) is true, but **not combined with e/f** → Would normally trigger P2, but the presence of a, b, and c overrides this.  
- Feedback confirms P2 is incorrect, reinforcing that **a + b + c** = P0.  

**Unresolved Alternatives:**  
- No evidence rules out that **a + b + c** could be insufficient in cases where the deadline (d) is extremely imminent. However, the policy explicitly prioritizes operational blockage over deadlines.  
- The structure of the three conditions is inferred from the feedback and facts; further data would clarify if other combinations (e.g., d + e) ever override a + b + c.  

**Future Guidance:**  
Always check for **a + b + c** first. If true, assign **P0** regardless of deadlines or sender status. If false, proceed to evaluate deadlines (d) and sender urgency (e/f) in order.
