---
name: dependency-r11-r15
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence `index_accounts` must precede `map_lines`, but `map_lines` failure indicates unmet prerequisites beyond the presence of `account_index`.  

**Observations Establish:**  
- `index_accounts` was successfully applied (produced `account_index`), confirming its necessity for downstream steps.  
- `map_lines` failed with irreversible failure (`candidate_void`), ruling out its successful application under the recorded conditions.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Ruled-Out:** `map_lines` could not be applied after `index_accounts` in this instance, likely due to missing data (e.g., unprocessed `source_rows` or incomplete mapping logic).  
- **Untested:** If `source_rows` were available or additional preprocessing (e.g., `expand_period`) were applied, `map_lines` might succeed, but this remains unverified.  

**Alternative Explanations:**  
- The failure could stem from incorrect parameters in `map_lines` (e.g., mismatched reporting lines).  
- The `map_lines` tool may require `period_expanded` or `store_expanded` to be explicitly expanded, which were not applied in this trajectory.  

**Applicability:**  
- `index_accounts` is a prerequisite for `map_lines` in this context.  
- `map_lines` failure does not disprove its general utility but highlights dependency on unobserved factors (e.g., data completeness).
