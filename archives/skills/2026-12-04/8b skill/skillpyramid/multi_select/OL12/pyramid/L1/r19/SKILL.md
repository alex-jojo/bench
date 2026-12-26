---
name: multi-select-ol12-r19
description: |
  Section Inclusion Rules Based on Attributes with Reused Foundational Sections
---

# Provisional Skill: Section Inclusion Rules Based on Attributes  
**Supported Rules:**  
1. **Cohort Training (cohort_training = true)** requires section **c** (training details).  
   - *Evidence:* Trajectory R19 includes section `c` with correct fields (`training_session`, `training_date`).  
2. **Cross-City Move (cross_city_move = true)** does **not** require section **e** if **support_requested = false**.  
   - *Evidence:* Trajectory R19 excludes section `e` despite `cross_city_move = true` and `support_requested = false`.  
3. **Normally Remote (normally_remote = true)** requires section **f** (access slot).  
   - *Evidence:* Trajectory R19 includes section `f` with correct field (`access_slot`).  
4. **Company Equipment (company_equipment = true)** does **not** require section **g** if **support_requested = false**.  
   - *Evidence:* Trajectory R19 excludes section `g` despite `company_equipment = true` and `support_requested = false`.  

## Workflow
[reuse skill: always-required-sections | when: onboarding_letter_generated | provides: foundational_sections]  
1. If cohort_training = true, include section `c` with fields `training_session` and `training_date`  
2. If cross_city_move = true and support_requested = false, exclude section `e`  
3. If normally_remote = true, include section `f` with field `access_slot`  
4. If company_equipment = true and support_requested = false, exclude section `g`  

## Verification
Confirm conditional sections (c/e/f/g) are included/excluded based on attribute values. Foundational sections (a/b) are provided by the reused skill.

## Constraints / Guardrails
- Conditional logic must follow exact attribute dependencies  
- No additional sections may be included beyond those specified
- Must use the reused skill for foundational sections
