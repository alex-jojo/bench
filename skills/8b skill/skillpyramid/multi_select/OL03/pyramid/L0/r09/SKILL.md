---
name: multi-select-ol03-r09
description: |
  **Skill:**
---

**Skill:**  
When preparing onboarding sections for an employee moving from another city (`cross_city_move = true`), include **"Relocation support" (e)** regardless of `support_requested` status. [reuse skill: appointment-requirement | when: always | provides: mandatory appointment section]. If the company issues equipment (`company_equipment = true`), add **"Remote access" (f)**. **"Referral award" (x)** and **"Anniversary benefit" (y)** were included in this case but are not definitively tied to the observed conditions, leaving their applicability unresolved.  

**Observations:**  
- `a` (Appointment) was rewarded first, indicating it is always required.  
- `e` (Relocation support) was added despite `support_requested = false`, suggesting it is required for cross-city moves.  
- `f` (Remote access) was added due to `company_equipment = true`, aligning with a possible policy linking equipment issuance to remote access.  
- `x` and `y` were included but lack explicit policy justification in this instance, preserving alternative explanations.  

**Unresolved:**  
The inclusion of `x` and `y` remains untested; their necessity depends on unstated rules. The trajectory does not rule out other scenarios where these sections might or might not apply.
