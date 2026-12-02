---
name: multi-select-ol06-r16
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules  
**Supported Rules:**  
- **`cross_city_move` (true)** → **Include section `e`** (relocation contact and deadline).  
- **`normally_remote` (false)** → **Include section `f`** (access slot).  
- **`support_requested` (false)** → **Exclude section `c`** (training session, even though `cohort_training` is true).  
- **`company_equipment` (true)** → **Exclude section `g`** (company equipment, as handover method and relocation details are sufficient).  

**Evidence for Inclusion/Exclusion:**  
- **Section `a` (position, start date)** is always required (observed in final draft).  
- **Section `b` (contact name, email)** is always required (observed in final draft).  
- **Section `d` (handover method, date)** is included due to `cross_city_move` (observed in final draft).  
- **Section `e` (relocation contact, deadline)** is included due to `cross_city_move` (observed in final draft).  
- **Section `f` (access slot)** is included due to `normally_remote` being false (observed in final draft).  
- **Section `c` (training session)** is excluded despite `cohort_training` being true, as `support_requested` is false (final draft does not include it).  
- **Section `g` (company equipment)** is excluded despite `company_equipment` being true, as handover details (section `d`) and relocation info (section `e`) suffice (final draft does not include it).  

**Unresolved Alternatives:**  
- **Company equipment** (`company_equipment: true`) may require a section, but the final draft excludes it. This could imply a policy that prioritizes relocation-related sections over equipment details when `cross_city_move` is true.  
- **Training session** (`cohort_training: true`) may be required, but the final draft excludes it. This could suggest a policy that excludes training sections when `support_requested` is false, even if `cohort_training` is true.  

**Policy Ambiguity:**  
- The rule for `company_equipment` and `training_session` is not universally defined. The final draft’s success hinges on excluding these sections despite their attributes being true, indicating that the policy may depend on additional, unobserved factors (e.g., whether equipment is explicitly requested or if training is tied to relocation support).  

**Final Note:**  
The observed trajectory confirms that `cross_city_move` and `normally_remote` directly dictate section inclusion, while `support_requested` and `company_equipment` may be excluded based on contextual priorities not fully specified in the policy.
