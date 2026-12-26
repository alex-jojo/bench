---
name: multi-select-ol10-r11
description: |
  Provisional Skill: Avoid Duplicate Sections in Draft
---

### Provisional Skill: Avoid Duplicate Sections in Draft

**Observations from Trajectory R11:**  
- The draft included **two copies of section "a"** (position and start date).  
- The first write of section "a" was rewarded (reward: 1), but the second write added no reward (reward: 0).  
- Submission occurred with duplicates, resulting in **task_success: false**.  

**Established Rules:**  
- **Duplicate sections are invalid** and disqualify the letter, even if fields are correct.  
- Each required section must be appended **exactly once**.  

**Unresolved Alternatives:**  
- The policy does not explicitly state whether sections are required based on attributes (e.g., `cross_city_move` or `company_equipment`).  
- The reference data includes fields like `relocation_contact` and `referral_code`, but their inclusion in the draft is untested in this episode.  

**Evidence-Driven Inferences:**  
- **Excluded Possibility:** Duplicates (e.g., writing section "a" twice) are **ruled out** as valid.  
- **Untested Possibility:** Whether sections like "c" (relocation support) or "e" (benefit details) are required depends on attributes like `support_requested` (true here) or `normally_remote` (true here).  

**Actionable Rule:**  
Always verify that each section is written **once and only once**. Duplicates, even with correct field values, result in task failure.
