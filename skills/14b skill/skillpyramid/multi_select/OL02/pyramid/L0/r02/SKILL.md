---
name: multi-select-ol02-r02
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rule:**  
When `cohort_training` is true, `company_equipment` is true, `cross_city_move` is true, `support_requested` is false, and `normally_remote` is false, the sections **a**, **b**, and **d** are required in the onboarding letter. These sections correspond to:  
- **a**: Position and start date.  
- **b**: Contact name and email.  
- **d**: Handover method and date.  

**Evidence from Trajectory R02:**  
- The successful submission included sections **a**, **b**, and **d** with correct field values.  
- Other sections (e.g., training details, relocation support) were omitted, and the task still succeeded, implying they are not required under these conditions.  

**Unresolved Alternatives:**  
- The absence of sections related to `cohort_training` (e.g., training session details) or `company_equipment` (e.g., equipment issuance) in the draft does not confirm they are never required. They may be conditionally required in other scenarios (e.g., if `support_requested` were true).  
- The policy allows sections to depend on up to two attributes, but this example does not clarify which combinations trigger other sections.  

**Conclusion:**  
Under the observed conditions, include sections **a**, **b**, and **d**. Do not assume exclusivity for other sections without further evidence.
