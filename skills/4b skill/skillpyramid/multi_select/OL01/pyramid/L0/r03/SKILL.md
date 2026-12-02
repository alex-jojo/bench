---
name: multi-select-ol01-r03
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Inclusion of Section "e" (Relocation Support) is required when `support_requested` is true.**  

**Evidence for Inclusion:**  
- The work order explicitly sets `support_requested = true`.  
- The reference sheet includes fields for `relocation_contact` and `relocation_deadline` (Section "e"), which are relevant to relocation support.  
- The policy mandates that sections are included based on the five attributes. Since `support_requested` is true, Section "e" must be included.  

**Evidence for Exclusion (Untested Alternative):**  
- The trajectory omitted Section "e" entirely, leading to a failed task.  
- The final draft included only Sections "a", "b", "c", and "d", missing "e". This suggests that the user did not apply the policy correctly, but the policy itself does not exclude "e" when `support_requested` is true.  

**Alternative Explanation:**  
- The user may have misjudged the relevance of Section "e" to the employee’s case, but the policy and reference data clearly indicate that "e" is required when `support_requested` is true.  

**Unresolved Cases:**  
- Whether Section "e" is required in cases where `support_requested` is true but `cross_city_move` is false (e.g., internal relocation). The trajectory does not test this scenario.  

**Key Rule:**  
- **If `support_requested` is true, Section "e" must be included in the letter.**  
- **Duplicating sections (e.g., Section "a") is invalid and results in a reward of 0.**
