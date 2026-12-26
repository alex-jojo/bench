---
name: MX-mx03-h09
description: |
  **Skill:**
---

**Skill:**  
When evaluating email priority, prioritize **Condition 3** if the sender is an executive (e) even if service failure (a) and no workaround (c) are present but the customer’s business is unaffected (¬b). This overrides lower conditions.  

**Observations from H09:**  
- a (service failure) and c (no workaround) are true, but b (business affected) is false → Conditions 1 and 2 are false.  
- e (sender is executive) is true → Condition 3 applies, resulting in **P2**.  

**Unresolved Alternatives:**  
- If the customer’s business were affected (b true), Condition 1 (a ∧ b ∧ c) would trigger **P0**, even with e true.  
- If no deadline (¬d) and non-executive sender (¬e), default to **P3**.  

**Instance-Specific Guidance:**  
Executives’ requests (e) automatically qualify for **P2** unless higher conditions (1 or 2) are met. Always verify b (business impact) when a and c are true.
