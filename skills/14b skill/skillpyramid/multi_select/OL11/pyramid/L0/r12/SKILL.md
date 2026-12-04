---
name: multi-select-ol11-r12
description: |
  Provisional Skill: Onboarding Letter Section Inclusion
---

### Provisional Skill: Onboarding Letter Section Inclusion

**Established Rules from Observations (Trajectory R12):**  
- **Sections a, b, d are required** when the work order includes `position`, `contact_name`, `contact_email`, `handover_method`, and `handover_date`. These fields were correctly populated in the draft, earning rewards.  
- **Section f (access_slot)** is required when `normally_remote` is true (as in this case). However, the value must match the reference data exactly (e.g., `2027-07-26 14:00 UTC`), not a future date like `2028-07-17`. An incorrect value invalidates the section.  

**Untested Possibilities:**  
- Whether **company_equipment** (true) or **cross_city_move** (false) triggers additional sections (e.g., equipment details or relocation support). These were not included in the draft, but their absence may be due to policy ambiguity or catalog structure.  

**Evidence-Ruled-Out Cases:**  
- Sections unrelated to the provided fields (e.g., `relocation_contact`, `referral_code`, `benefit_name`) are **not required** in this scenario, as no reward was given for omitting them.  

**Unresolved Alternatives:**  
- The policy for section inclusion may depend on combinations of attributes (e.g., `company_equipment` + `normally_remote`). Without further data, it’s unclear if other sections (e.g., equipment details) are required.  

**Actionable Guidance:**  
Always verify field values against the work order’s reference data. Include sections a, b, d, and f when `normally_remote` is true, but exclude others unless explicitly triggered by the flags.
