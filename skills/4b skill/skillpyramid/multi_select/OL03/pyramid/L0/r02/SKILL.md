---
name: multi-select-ol03-r02
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Rules**
---

**Provisional Skill: Onboarding Letter Section Inclusion Rules**  
Based on the trajectory, the following rules are supported:  
- **Sections a, b, c, e, f are required** when:  
  - `cohort_training` is true (training_section `c` is included).  
  - `cross_city_move` is true (relocation details in `e`).  
  - `support_requested` is true (relocation support in `e`).  
  - `normally_remote` is true (access_slot in `f`).  
  - `position` and `start_date` (section `a`) are always required.  
  - `contact_name` and `contact_email` (section `b`) are always required.  

**Unresolved Alternative**:  
- **Section x (referral_code)** is included in the draft but not required, as evidenced by the task failure (`task_success`: false). The reference data includes `referral_code` for section `x`, but the policy does not mandate it. This suggests **section x is not required** in this instance, though the reference sheet may include it as a placeholder.  

**Evidence**:  
- The final draft includes section `x` but fails, indicating it is **not required**.  
- Sections `a, b, c, e, f` are correctly included with all fields matching the reference.  
- No evidence supports the inclusion of `x` based on the five attributes.  

**Policy Implication**:  
- The policy requires evaluating each section independently. Section `x` is not required here, but its inclusion in the draft led to a failed task. Alternative explanations (e.g., a missing section) are unresolved.
