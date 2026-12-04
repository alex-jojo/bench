---
name: multi-select-ol03-r07
description: |
  Provisional Skill: Section Inclusion Based on Flags and Data Integrity
---

### Provisional Skill: Section Inclusion Based on Flags and Data Integrity

**Observations from Trajectory R07:**
- **Sections a-e** were written with correct field values (e.g., position, contact info, training details, handover method, relocation info).  
- **Duplicate section a** was appended, which caused the task to fail despite correct initial entries.  
- **Missing sections** (e.g., equipment, access slot, referral code, benefit name) were not included in the draft.  
- **Flags** indicate:  
  - `cross_city_move`: true (relocation section e included).  
  - `support_requested`: true (relocation section e included).  
  - `cohort_training`: true (training section c included).  
  - `company_equipment`: true (no equipment section in draft).  
  - `normally_remote`: false (no on-site work section in draft).  

**Evidence for Inclusion/Exclusion:**  
- **Required sections** (a-e) were included but **duplicates disqualify success** (observed in step 6: second write of section a earned 0 reward).  
- **Untested possibilities:**  
  - Sections for `company_equipment` (e.g., equipment details) or `normally_remote` (e.g., work location policy) may be required but were omitted.  
- **Evidence ruling out:**  
  - Sections not in the draft (e.g., access slot, referral code) are not required in this case, as their fields were not referenced in the work order.  

**Unresolved Alternatives:**  
- The catalog may require additional sections (e.g., equipment, benefits) based on flags not explicitly tied to the observed sections.  
- The policy may enforce **exactly one instance** of each required section, with **duplicates invalidating the entire draft**.  

**Applicability:**  
- Always include sections with correct fields **once**.  
- Exclude sections not referenced in the work order.  
- **Test** for missing sections tied to flags (e.g., `company_equipment` → equipment section).  

**Cited Trajectory:** R07 (duplicate section a, missing sections, task failure).
