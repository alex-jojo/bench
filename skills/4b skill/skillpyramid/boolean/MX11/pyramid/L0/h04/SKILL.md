---
name: MX-mx11-h04
description: |
  The email explicitly states \"This is urgent. Please act immediately...\" (fact **f**), which triggers the highest priority **P0**. The sender is not an executive (fact **e** is false), and while the customer’s business is affected (fact **b** is true), the explicit urgency (fact **f**) overrides other factors. The deadline (fact **d**) is also true, but **f** takes precedence as the first condition in the ordered checks.
---

The email explicitly states "This is urgent. Please act immediately..." (fact **f**), which triggers the highest priority **P0**. The sender is not an executive (fact **e** is false), and while the customer’s business is affected (fact **b** is true), the explicit urgency (fact **f**) overrides other factors. The deadline (fact **d**) is also true, but **f** takes precedence as the first condition in the ordered checks. 

**Skill:**  
If the email explicitly requests urgent action (**f**), prioritize **P0** regardless of other factors like deadlines or customer impact. This is confirmed by the email’s direct urgency, which is a stronger condition than deadlines or business impact.  

**Instance-specific guidance:**  
- **f** (explicit urgent request) → **P0**.  
- **b** (customer impact) and **d** (deadline) are secondary unless **f** is absent.  
- **e** (executive sender) and **a** (service failure) are irrelevant here.  

**Unresolved alternative:**  
If the email includes both **f** and **d**, **f** always takes precedence.
