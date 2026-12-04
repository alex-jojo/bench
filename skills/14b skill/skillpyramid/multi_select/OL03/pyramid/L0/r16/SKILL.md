---
name: multi-select-ol03-r16
description: |
  Provisional Skill: Section Inclusion and Field Accuracy Based on Flags
---

### Provisional Skill: Section Inclusion and Field Accuracy Based on Flags

**Supported Rules:**
- **Section 'a' (Position & Start Date):** Always required. Observed in R16 with correct values (`position`, `start_date`).  
- **Section 'b' (Contact Info):** Always required. Observed in R16 with correct values (`contact_name`, `contact_email`).  
- **Section 'd' (Handover Details):** Always required. Observed in R16 with correct values (`handover_method`, `handover_date`).  
- **Section 'f' (Access Slot):** Required, but **field values must match the work order exactly**. In R16, the `access_slot` was incorrectly set to `2028-07-17 14:00 UTC` (year and date mismatched with `2027-07-26`). This error invalidated the section.  
- **Section 'c' (Training Details):** Likely required when `cohort_training` is true or `training_session` is provided. In R16, `cohort_training` is false, but `training_session` (`TR-8412`) and `training_date` (`2027-07-27`) exist in the reference. This suggests **section 'c' may be conditionally required** (e.g., if `training_session` is present), but it was **omitted** in R16, contributing to task failure.  
- **Section 'e' (Remote Work):** Likely required when `normally_remote` is true. In R16, `normally_remote` is true, but **section 'e' was not included**, leaving this untested.  
- **Section 'g' (Relocation Support):** Likely required if `cross_city_move` or `support_requested` is true. In R16, both are false, so **excluded** per policy.  

**Unresolved Alternatives:**  
- The policy for section 'c' inclusion is ambiguous. While `cohort_training` is false, the presence of `training_session` in the reference may imply it is still required. This requires clarification.  
- The omission of section 'e' (remote work) when `normally_remote` is true may indicate a missing rule or an untested edge case.  

**Evidence:**  
- R16: Task failed due to incorrect `access_slot` in section 'f' and missing sections (e.g., 'c', 'e').  
- Correct sections (a, b, d) were included but incomplete.  

**Actionable Insight:**  
Always verify **all fields** in included sections against the work order, especially dates and IDs. Test conditional section inclusion (e.g., 'c', 'e') based on flags and reference data, even when flags suggest exclusion.
