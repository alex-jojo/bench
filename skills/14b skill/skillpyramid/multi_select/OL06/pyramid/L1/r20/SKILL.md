---
name: multi-select-ol06-r20
description: |
  Provisional Skill with Delegated Appointment Requirement
---

### Provisional Skill

**Supported Rules:**  
- [reuse skill: universal-appointment-requirement | when: onboarding task initiated | provides: include section a]  
- **Training schedule (c)** is required when **cohort_training** is true (employee attends cohort training).  
- **Equipment handover (d)** is included despite **company_equipment** being false, suggesting it may be a standard step regardless of equipment issuance.  
- **Remote access (f)** is added even though **normally_remote** is false, indicating it may be a universal onboarding step.  
- **Referral award (x)** and **Anniversary benefit (y)** are included, though no direct facts link them to the request, implying they may be part of a standard onboarding checklist.  

**Excluded Possibilities:**  
- **Relocation support (e)** is not required here, despite **support_requested** being true. This suggests the policy does not mandate section **e** for relocation support requests, or the reference material may associate it with other conditions not met in this case.  

**Unresolved Alternatives:**  
- **Onboarding contact (b)** and other sections (e.g., **Referral award** or **Anniversary benefit**) were not tested in this trajectory. Their inclusion or exclusion cannot be confirmed without further evidence.  

**Citations:**  
- Trajectory **R20** shows successful inclusion of **a, c, d, f, x, y**.  
- **support_requested = true** but **e** was not added, ruling out its mandatory linkage to relocation support in this context.  
- **company_equipment = false** but **d** was added, indicating it may not depend on equipment issuance.  

This skill delegates the universal appointment requirement to a shared atomic capability while retaining distinct conditional logic for other sections.
