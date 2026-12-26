---
name: dependency-r11-r18
description: |
  Provisional Skill: **Expand Period Group for Period Key Materialization**
---

### Provisional Skill: **Expand Period Group for Period Key Materialization**

**Supported Rules:**  
- To achieve the required output `period_expanded` (targeting period key materialization), the `expand_period` tool must be applied.  
- The trajectory shows that expanding account and store groups (`expand_account`, `expand_store`) alone does not satisfy the publication requirement, as the terminal outcome rejects publication despite completing 2/3 of required outputs.  

**Applicability:**  
- This rule applies when the work order explicitly requires `period_expanded` as the deliverable. The failure in trajectory R18 (publication rejected after expanding account/store but not period) confirms that `expand_period` is a prerequisite for meeting the target.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** Expanding only account/store groups (without `expand_period`) is insufficient for publication.  
- **Untested:** Whether alternative paths (e.g., mapping or aggregation) could indirectly enable period key materialization.  

**Unresolved Cases:**  
- The trajectory does not confirm if `expand_period` alone is sufficient or if additional steps (e.g., `map_lines`, `aggregate`) are required post-expansion.  

**Cited Evidence:**  
- Trajectory R18: `expand_account` and `expand_store` completed but `period_expanded` missing → publication rejected.  
- Terminal outcome: `new_required_outputs_completed=2` (account_expanded, store_expanded) but `period_expanded` unmet.  

**Alternative Explanations Preserved:**  
- The system might require combining `expand_period` with other operations (e.g., `map_lines`) to finalize the period key.
