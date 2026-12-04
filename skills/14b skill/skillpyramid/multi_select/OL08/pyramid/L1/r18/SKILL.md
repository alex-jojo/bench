---
name: multi-select-ol08-r18
description: |
  Provisional Skill for Onboarding Letter Section Inclusion using flag evaluation
---

### Provisional Skill for Onboarding Letter Section Inclusion

**[reuse skill: evaluate-flags-for-section-inclusion | when: evaluating section inclusion rules | provides: determines required sections based on work order flags]**

**Observed Inclusion Rules (from trajectory R18):**  
- **Section a** (position, start_date) is **always required**.  
- **Section b** (contact details) is **always required**.  
- **Section d** (handover method/date) is **always required** when `handover_method` and `handover_date` are present in the reference data.  
- **Section e** (relocation contact/deadline) is **required if `support_requested` is true**, regardless of `cross_city_move`.  
- **Section f** (access slot) is **always required** when `access_slot` is present in the reference data.  

**Evidence from R18:**  
- `support_requested`: true → Section e included.  
- `company_equipment`: true (but no equipment-related section added; unresolved).  
- `normally_remote`: true (access slot included, but no direct link to this flag).  

**Untested Possibilities:**  
- Whether `cross_city_move` affects sections (e.g., relocation details).  
- Whether `normally_remote` or `cohort_training` influence other sections (e.g., training-related sections).  

**Excluded Alternatives:**  
- Sections not referenced in the work order (e.g., equipment, referral code, benefit name) are **not required** in this case.  

**Limitations:**  
A single example cannot confirm universal rules. For instance, `company_equipment` being true might trigger a section in other cases, but this trajectory does not test that.
