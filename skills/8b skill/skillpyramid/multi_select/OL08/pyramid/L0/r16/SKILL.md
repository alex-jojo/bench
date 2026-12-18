---
name: multi-select-ol08-r16
description: |
  **Skill:**
---

**Skill:**  
When `support_requested` is true, section **e** ("Relocation support") is required. If the employee is staying in the same city (`cross_city_move` is false) but has requested relocation support, section **d** ("Equipment handover") is also required, even if `company_equipment` is false. This aligns with the observed trajectory (R16), where `support_requested` and `cross_city_move` being false triggered sections **d** and **e**. However, the dependency of **d** on `company_equipment` remains untested, as the policy may allow **d** to apply independently of equipment issuance when relocation support is requested.  

**Evidence:**  
- **e** was added due to `support_requested` = true (rewarded).  
- **d** was added despite `company_equipment` = false, suggesting it may depend on relocation support rather than equipment issuance.  
- **a** ("Appointment") was added as a standard requirement, untested but consistent with onboarding workflows.  

**Unresolved:**  
The policy for **d** may not strictly depend on `company_equipment`, but this remains unconfirmed. Alternative explanations (e.g., **d** for non-remote setups) are not ruled out.
