---
name: multi-select-ol09-r11
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The onboarding letter must include each required section exactly once, with all fields correctly populated. Duplicates of any section (even with identical field values) are invalid and result in a failed task.  

**Supported Rules:**  
1. **Section Uniqueness:** Each required section must appear once in the draft. The trajectory confirms this: the second write of section `a` (with identical fields) was rejected, and the submission failed due to duplication.  
2. **Field Accuracy:** All fields in included sections must match the reference values. The final draft correctly populated all fields for sections `a`–`f`, except for the duplicate `a`, which invalidated the submission.  

**Evidence-Ruled-Out Possibility:**  
The `company_equipment` flag being true does not require a specific section in the letter. The reference data includes no section explicitly tied to `company_equipment`, and the trajectory does not include such a section in the final draft.  

**Unresolved Alternative:**  
Whether the `cross_city_move` flag (true) necessitates additional sections (e.g., a relocation summary) is not resolved. The reference data includes `relocation_contact` and `relocation_deadline` in section `e`, which were correctly included, but the task failure was due to duplication, not missing sections.  

**Key Trajectory Reference:**  
- **Trajectory ID R11:** The second write of section `a` (duplicate) resulted in a reward of 0, and the submission failed despite correct fields in all sections.  
- **Final Draft:** Contains seven sections, including a duplicate `a`, which violates the policy of "exactly one copy of every required section."  

**Preserved Alternative:**  
The `support_requested` flag being false does not exclude the inclusion of relocation-related sections (e.g., `e`). The trajectory includes `e` with correct values, even though `support_requested` is false.
