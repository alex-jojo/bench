---
name: multi-select-ol02-r14
description: |
  Provisional Skill: Section Inclusion Rules Based on Flags
---

### Provisional Skill: Section Inclusion Rules Based on Flags

**Observations from Trajectory R14:**  
- **Required Sections Identified:**  
  - **Section a** (position, start_date): Always required (rewarded with 1).  
  - **Section b** (contact details): Always required (rewarded with 1).  
  - **Section c** (training session/date): Required when `cohort_training` is true (rewarded with 1).  
  - **Section d** (handover method/date): Required when `company_equipment` is false (rewarded with 0, but included).  
  - **Section e** (relocation contact/deadline): Required when `cross_city_move` is true (rewarded with 0, but included).  
  - **Section f** (access slot): Required when `normally_remote` is false (rewarded with 0, but included).  
  - **Section x** (referral code): Included in the draft but **untested** (no reward or exclusion).  

**Evidence-Based Rules:**  
- Sections **a**, **b**, **c**, **d**, **e**, **f** are conditionally required based on the flags (`cohort_training`, `company_equipment`, `cross_city_move`, `normally_remote`).  
- **Section x** (referral code) is included in the draft but **no evidence** confirms its requirement or exclusion.  

**Unresolved Alternatives:**  
- **Section x** may or may not be required. The reference data includes it, but the policy does not explicitly link it to any flag.  
- The task failure (`task_success: false`) may stem from an untested rule (e.g., section x being unnecessary) or a policy misinterpretation.  

**Conclusion:**  
Include sections **a**, **b**, **c**, **d**, **e**, **f** based on the flags. **Section x** requires further validation. Avoid adding sections not tied to the flags unless explicitly required by policy.  

**Cited Trajectory:** R14 (sections a–f included with partial rewards; task failed despite correct field values).
