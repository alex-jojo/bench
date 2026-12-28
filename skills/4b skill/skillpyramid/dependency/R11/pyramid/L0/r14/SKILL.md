---
name: dependency-r11-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The tool `load_dictionary` cannot be applied if the dictionary is already attached (as indicated by `dictionary_attached` in `starting_stock`). Attempting to re-attach it voids the candidate and ends the order.  

**Established Conditions:**  
- The `load_dictionary` operation failed in trajectory `R14` due to a `candidate_void` error, confirming that the dictionary was already attached (per `starting_stock`).  
- The `expand_account` operation succeeded, validating that expanding account groups is permissible when prerequisites (e.g., `base_worksheet`) are present.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Whether the dictionary could be attached without prior `dictionary_attached` (e.g., via alternative workflows).  
- **Ruled-Out:** Reapplying `load_dictionary` after it is already attached, as this voids the candidate (as observed in `R14`).  

**Alternative Explanations:**  
- The failure in `R14` might stem from a misalignment between the dictionary’s expected format and the worksheet’s structure, but the `starting_stock` explicitly includes `dictionary_attached`, ruling out missing prerequisites.  
- The `expand_account` success confirms that account expansion is valid when `base_worksheet` is available, but no evidence exists about its necessity for the final output (`source_rows`).  

**Applicability:**  
- Use `load_dictionary` only if `dictionary_attached` is not already present.  
- Expand account groups when `base_worksheet` is available, but avoid redundant operations.
