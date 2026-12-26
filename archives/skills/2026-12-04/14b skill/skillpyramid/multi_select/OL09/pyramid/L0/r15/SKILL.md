---
name: multi-select-ol09-r15
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rule:**  
When `cohort_training` is **true**, `company_equipment` is **true**, `normally_remote` is **true**, and `cross_city_move` is **false**, the following sections are required:  
- **a** (position, start_date)  
- **b** (contact details)  
- **c** (training session/date)  
- **d** (handover method/date)  
- **f** (access slot)  

**Evidence from Trajectory R15:**  
- The work order had `cohort_training: true`, `company_equipment: true`, `normally_remote: true`, `cross_city_move: false`, and `support_requested: true`.  
- The successful draft included sections **a, b, c, d, f** with correct fields.  
- No sections related to relocation support (e.g., `relocation_contact`, `relocation_deadline`) were included, despite `support_requested: true`, suggesting `cross_city_move: false` overrides this.  

**Untested Possibilities:**  
- Whether `support_requested: true` alone (without `cross_city_move: false`) would require a relocation section.  
- Whether `company_equipment: false` would exclude section **d** (handover method/date).  

**Excluded Possibilities:**  
- The inclusion of sections unrelated to the observed attributes (e.g., `referral_code`, `benefit_name`) is ruled out by the successful draft in this case.  

**Note:** A single example cannot establish universal rules. Alternative explanations (e.g., `normally_remote` influencing access_slot) remain plausible but untested here.
