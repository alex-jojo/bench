---
name: multi-select-ol08-r11
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The onboarding letter includes sections based on the work order's attributes. **Sections a (position/start_date), b (contact info), c (training), e (relocation), and f (access slot)** are required when:  
- `cohort_training` is true (section c),  
- `cross_city_move` is true (section e),  
- `normally_remote` is false (section f).  

**Evidence for inclusion:**  
- `cohort_training: true` → section c (training details) is included.  
- `cross_city_move: true` → section e (relocation contact/deadline) is included.  
- `normally_remote: false` → section f (access slot) is included.  
- `position` and `contact info` are always required (as per reference and task context).  

**Evidence for exclusion:**  
- `support_requested: false` → sections d (handover method/date), g (referral code), and h (benefit name) are not included, as their fields are not required under the current flags.  

**Unresolved alternatives:**  
- **Section d (handover_method/handover_date):** While `cross_city_move` is true, the absence of `support_requested: true` may rule out its inclusion. However, the reference provides values for these fields, and their exclusion could depend on untested policies (e.g., whether relocation support is tied to `support_requested`).  
- **Section g (referral_code) and h (benefit_name):** These fields are present in the reference but not included in the draft. Their inclusion might depend on untested conditions (e.g., `normally_remote` or `company_equipment`), though the current flags do not explicitly require them.  

**Conclusion:**  
The draft correctly includes sections based on the flags, but untested scenarios (e.g., handover details or benefits) remain unresolved. The policy appears to prioritize sections tied to explicit flags like `cohort_training` and `cross_city_move`, while other sections are excluded unless explicitly required.
