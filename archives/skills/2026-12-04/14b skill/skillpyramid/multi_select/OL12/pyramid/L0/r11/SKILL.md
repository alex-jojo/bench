---
name: multi-select-ol12-r11
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Observed Inclusions (from trajectory R11):**
- **Section a** (position, start_date): Always included.  
- **Section b** (contact_name, contact_email): Always included.  
- **Section d** (handover_method, handover_date): Included when `company_equipment` is **true** (observed here).  
- **Section e** (relocation_contact, relocation_deadline): Included when `support_requested` is **true** (observed here, despite `cross_city_move` being false).  
- **Section f** (access_slot): Included when `normally_remote` is **false** (observed here).  

**Unresolved Alternatives:**
- **Section d** could be always required (e.g., if handover details are mandatory regardless of `company_equipment`).  
- **Section e** might depend on `cross_city_move` instead of `support_requested` (though `cross_city_move` was false here).  
- **Section f** might be tied to `company_equipment` or `cohort_training` (not tested in this case).  

**Excluded Possibilities:**
- **Section c** (training details) was not included here, even though `cohort_training` was **true**, suggesting it may not be required by this policy.  

**Evidence Basis:**  
- Trajectory R11: `task_success` = true, with sections a, b, d, e, f included based on the observed flags.  
- No conflicting examples provided to rule out alternative triggers for sections d, e, or f.  

**Applicability:**  
Use these rules for future tasks unless contradicted by new evidence.
