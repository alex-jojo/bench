---
name: multi-select-ol06-r03
description: |
  **Skill: Onboarding Section Selection Rules**
---

**Skill: Onboarding Section Selection Rules**  
**Supported Rules:**  
1. **Equipment handover (d)** is required when `company_equipment` is true (confirmed by trajectory step 2).  
2. **Remote access (f)** is required when `normally_remote` is true (confirmed by trajectory step 4).  
3. **Appointment (a)** is included as a default for onboarding workflows, though no explicit policy link to facts exists (untested possibility).  

**Excluded Rules:**  
- **Relocation support (e)** is not added despite `support_requested` being true. This could imply the policy excludes it when `cross_city_move` is false (employee stays in the same city), but this is unconfirmed.  
- **Anniversary benefit (y)** is added without a clear fact linkage, suggesting it may depend on start date or other untested criteria.  

**Unresolved Alternatives:**  
- The inclusion of **Referral award (x)** when `support_requested` is true may reflect an untested policy link, or it could be a default addition.  
- **Appointment (a)** might be required for all onboarding cases, but the policy does not explicitly mandate this.  

**Citation:** Trajectory IDs R03 steps 2, 4, and 5; observations confirm `company_equipment` and `normally_remote` trigger `d` and `f`, while `support_requested` and `cross_city_move` remain ambiguous.
