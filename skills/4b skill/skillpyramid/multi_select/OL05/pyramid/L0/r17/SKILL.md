---
name: multi-select-ol05-r17
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Rules**
---

**Provisional Skill: Onboarding Letter Section Inclusion Rules**  
Based on the trajectory, the following rules are supported:  
- **Sections a, b, d, e are required** when:  
  - `cross_city_move` is true (required for handover and relocation details).  
  - `support_requested` is true (relocation contact and deadline).  
  - `normally_remote` is false (sections a and b are always required regardless of remote status).  
- **Section c (training)** is excluded** despite `cohort_training` being false, as the policy does not mandate training sections for non-cohort participants.  

**Unresolved Alternatives**:  
- **Company_equipment** (true) does not trigger a required section (e.g., equipment details), as no such section exists in the final draft. This suggests the policy may not link `company_equipment` to section inclusion.  
- **Benefit_name** ("book voucher") is omitted, though it exists in the reference data, indicating it may not apply to this work order or is excluded by policy.  

**Evidence**:  
- Trajectory `R17` includes sections a, b, d, e, aligning with `cross_city_move` and `support_requested` flags.  
- Section c is absent, ruling out a requirement for training details when `cohort_training` is false.  
- Section c’s absence and the lack of a "equipment" section in the final draft suggest no policy rule links `company_equipment` to section inclusion.  

**Preserved Alternatives**:  
- The policy may require additional sections (e.g., equipment) under different conditions not tested here.  
- The "benefit_name" could be relevant but is excluded, possibly due to policy constraints or work order-specific overrides.
