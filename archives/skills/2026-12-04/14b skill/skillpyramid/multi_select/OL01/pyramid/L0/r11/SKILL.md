---
name: multi-select-ol01-r11
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (Evidence):**  
- **Section `a` (position, start_date)** is always required.  
- **Section `b` (contact_name, contact_email)** is always required.  
- **Section `c` (training_session, training_date)** is included when `cohort_training` is **true** (Trajectory R11).  
- **Section `d` (handover_method, handover_date)** is always required.  
- **Section `f` (access_slot)** is included when `normally_remote` is **true** (Trajectory R11).  

**Excluded Possibilities (Evidence Rules Out):**  
- **Sections for relocation support** (e.g., `relocation_contact`, `relocation_deadline`) are not included when `cross_city_move` is **false** and `support_requested` is **false** (Trajectory R11).  
- **Sections for company equipment** are not included when `company_equipment` is **true** (Trajectory R11), suggesting this flag may not directly trigger a section or the section is handled elsewhere.  

**Unresolved Alternatives (Untested):**  
- Whether `company_equipment` (true) requires a separate section (e.g., equipment details).  
- Whether `cross_city_move` (false) or `support_requested` (false) could require a "relocation not needed" section.  
- Whether other flags (e.g., `referral_code`, `benefit_name`) trigger sections not observed here.  

**Applicability:**  
This skill applies to work orders where `cohort_training` and `normally_remote` are known. Other flags (e.g., `cross_city_move`, `support_requested`) may require additional rules not tested here.  

**Caveat:**  
A single trajectory cannot confirm universal rules. For example, `company_equipment` being true may not always require a section, but this case does not test it.
