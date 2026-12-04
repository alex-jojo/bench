---
name: multi-select-ol04-r13
description: |
  Provisional Skill
---

### Provisional Skill

**Always Required Sections:**  
- **Section a** (position, start_date)  
- **Section b** (contact_name, contact_email)  

These sections are consistently rewarded (1) in the observed episode, indicating they are universally required regardless of flag states.

**Conditionally Required Sections (Observed Inclusion):**  
- **Section e** (relocation_contact, relocation_deadline) is included when `cross_city_move` is **true** (as in this case).  
- **Section f** (access_slot) may be required when `normally_remote` is **false** (employee is not remote).  

**Unrewarded Sections (Potential Exclusions):**  
- **Section c** (training_session, training_date) was included but not rewarded. Since `cohort_training` is **false**, this may indicate the section is **not required** when `cohort_training` is false.  
- **Section d** (handover_method, handover_date) and **section y** (benefit_name) were included but not rewarded. Their inclusion may depend on other untested conditions (e.g., `company_equipment` or presence of benefits in the reference data), but the evidence here does not confirm their necessity.

**Untested Possibilities:**  
- Whether `company_equipment` being **true** requires a section about equipment (not present in this draft).  
- Whether `support_requested` being **false** excludes relocation support sections (though `cross_city_move` is true, so section e was included).  

**Evidence Rules Out:**  
- Section c is **not required** when `cohort_training` is false (reward 0 despite correct fields).  
- Sections d and y may not be required in this configuration, though alternative explanations (e.g., missing conditions) remain unresolved.  

**Note:** A single episode cannot establish universal rules. Further testing is needed to confirm conditional inclusions for sections d, y, and others.
