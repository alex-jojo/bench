---
name: multi-select-ol10-r07
description: |
  **Skill Output:**
---

**Skill Output:**  
The observations establish that the employee is moving cross-city (true), requested relocation support (true), works remotely (true), and will not receive company equipment (false) or attend cohort training (false).  

**Supported Rules:**  
- **Section `e` (Relocation support)** is required because `support_requested` is true.  
- **Section `f` (Remote access)** is required because `normally_remote` is true.  
- **Section `b` (Onboarding contact)** is untested but plausible, as onboarding often involves contact.  

**Unconfirmed Alternatives:**  
- **Section `d` (Equipment handover)** is excluded because `company_equipment` is false, making it unnecessary.  
- **Section `x` (Referral award)** is untested and not directly tied to the facts, leaving it unresolved.  

**Resolution:**  
The draft included `a` (Appointment), `d` (Equipment handover), and `x` (Referral award), but `d` and `x` are unsupported. The correct sections should be `e` (Relocation support), `f` (Remote access), and `b` (Onboarding contact). The task failed due to incorrect inclusions and omissions.
