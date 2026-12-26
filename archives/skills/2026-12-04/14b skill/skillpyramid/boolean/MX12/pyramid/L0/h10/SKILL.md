---
name: MX-mx12-h10
description: |
  **Skill Extraction:**
---

**Skill Extraction:**

- **Observations:**  
  The email from an executive (e) explicitly requests urgent action (f), the customer’s business is blocked (b), and no workaround exists (c). These facts trigger conditions that elevate priority beyond the default (P3).  

- **Untested Possibility:**  
  The exact mapping of conditions to priorities (e.g., whether (e AND f) → P0 or (b AND c) → P1) is not fully confirmed, but the presence of **both b & c** and **e & f** suggests a high priority.  

- **Evidence Rules Out:**  
  The default (P3) is invalid because **b & c** (customer impact + no workaround) and **e & f** (executive urgency) are both true, which likely map to **P0** or **P1**.  

- **Instance-Specific Guidance:**  
  When **b & c** are true (customer impact + no workaround), prioritize **P1**. If the sender is an executive (e) and explicitly requests urgency (f), prioritize **P0**.  

- **Unresolved Alternatives:**  
  The exact condition hierarchy (e.g., whether (e AND f) overrides (b AND c)) remains ambiguous.  

**Skill:**  
> If an email from an executive explicitly requests urgent action (f) and the customer’s work is blocked with no workaround (b AND c), prioritize **P0** or **P1** based on the sender’s role and urgency, not the default (P3).
