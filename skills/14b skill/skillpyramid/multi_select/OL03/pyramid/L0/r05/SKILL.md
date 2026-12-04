---
name: multi-select-ol03-r05
description: |
  Provisional Skill for Onboarding Letter Sections
---

### Provisional Skill for Onboarding Letter Sections

**Established Rules from Observations (R05):**  
- **Section a** (position, start date) is included when the work order contains `position` and `start_date` fields.  
- **Section b** (contact name, email) is included when `contact_name` and `contact_email` are provided, regardless of flags.  
- **Section c** (training session, date) is included when `cohort_training` is **true** (observed here).  
- **Section e** (relocation contact, deadline) is included when `support_requested` is **true** (observed here).  

**Unresolved Alternatives:**  
- **Section d** (company equipment) is not included here (`company_equipment` is **false**), but it is unclear if this flag directly determines its inclusion.  
- **Section f** (remote work details) is not addressed in this episode, though `normally_remote` is **true**.  

**Evidence-Ruled-Out Possibilities:**  
- **Section e** is not excluded by `cross_city_move` being **false** (it was included due to `support_requested` being **true**).  
- **Section d** is not required when `company_equipment` is **false** (no attempt to include it here).  

**Untested Possibilities:**  
- Whether `normally_remote` (true) triggers inclusion of a remote-work-specific section (e.g., access slot details in section f).  
- Whether `cross_city_move` (false) could require a relocation section if `support_requested` were **true** (but section e was included here regardless).  

**Note:** A single episode cannot confirm universal rules. For example, section b’s inclusion might always depend on contact fields being present, but this is not tested here.
