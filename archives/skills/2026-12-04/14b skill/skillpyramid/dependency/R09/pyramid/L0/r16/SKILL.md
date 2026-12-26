---
name: dependency-r09-r16
description: |
  Provisional Skill: Account Dictionary Attachment Precedence for Mapping
---

### Provisional Skill: Account Dictionary Attachment Precedence for Mapping

**Observations:**  
In trajectory R16, the `map_lines` operation failed (voided the candidate) after `expand_account`, `index_accounts`, but **without** prior use of `load_dictionary`. The available outputs at the time of mapping included `source_rows` (from `expand_account`) and `account_index` (from `index_accounts`), but **not** `dictionary_attached`. This suggests that the absence of the attached dictionary may have caused the mapping failure, as the tool might rely on dictionary data for line assignments.

**Established Rules:**  
- `map_lines` requires the account dictionary to be attached (`dictionary_attached`) before execution.  
- The failure in R16 occurred despite having `source_rows` and `account_index`, indicating that `load_dictionary` is a **prerequisite** for `map_lines` in this context.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** `map_lines` can be executed without `dictionary_attached` (evidenced by the voided candidate in R16).  
- **Untested:** Whether `load_dictionary` is always required for `map_lines` (other trajectories may vary).  

**Alternative Explanations:**  
- The failure might stem from an incomplete `account_index` or missing period/store expansions, but the trajectory explicitly shows `period_expanded` and `store_expanded` were present. The most direct missing link is the unattached dictionary.  

**Applicability:**  
This skill applies when `map_lines` is used in workflows requiring account-specific mappings. Always check for `dictionary_attached` before invoking `map_lines`.  

**Unresolved Cases:**  
- Whether `load_dictionary` is universally required for `map_lines` across all configurations (requires further testing).
