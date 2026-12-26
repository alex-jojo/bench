---
name: multi-select-ol10-r03
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules:**  
1. **Sections a and b are always required** regardless of employee attributes.  
   - *Evidence:* Both sections were included in the successful draft (trajectory R03), and their fields (position/start_date, contact_name/email) are foundational for all onboarding letters.  

2. **Section d is required if `support_requested` is true**, even when `cross_city_move` is false.  
   - *Evidence:* The employee requested relocation support (`support_requested`: true), and section d (handover details) was included in the draft. This aligns with the need to document relocation logistics despite no cross-city move.  

**Unresolved Alternatives:**  
- **Section c (training)**: The employee’s `cohort_training` is true, but section c was not included in the draft. This could imply:  
  - The policy for training sections depends on additional criteria (e.g., `training_date` or `training_session` fields), or  
  - The training details were omitted due to a policy exception (e.g., if `normally_remote` is false, training might be handled differently).  
  - *Evidence does not rule out either possibility.*  

- **Section e (equipment)**: `company_equipment` is true, but section e was not included. This could indicate:  
  - The equipment section is conditionally required based on attributes not explicitly listed (e.g., `normally_remote`), or  
  - The equipment details were excluded due to a policy oversight.  
  - *Evidence does not confirm or deny this.*  

**Citations:**  
- Trajectory R03: `support_requested` = true, `cross_city_move` = false, and section d was included.  
- All sections in the final draft (a, b, d) match the reference data, confirming their correctness.  

**Applicability:**  
These rules apply to cases where `support_requested` is true and `cross_city_move` is false. Other scenarios (e.g., `support_requested` = false) require further testing.
