---
name: dependency-r08-r16
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The `map_lines` tool requires the `dictionary_attached` output to function correctly. If the dictionary is not loaded, applying `map_lines` results in a candidate void, as observed in trajectory `R16`.  

**Observations Establish:**  
- **Tested Rule:** The `map_lines` tool failed in trajectory `R16` due to a prerequisite missing (`dictionary_attached` not present), leading to a candidate void.  
- **Untested Possibility:** The failure could alternatively stem from data inconsistencies in `source_rows` or misalignment between account indices and reporting lines, though the evidence does not confirm this.  

**Alternative Explanations:**  
- The `aggregate` tool (required for `store_totals`) was not used, but this does not directly explain the `map_lines` failure.  
- The `load_dictionary` tool was skipped in `R16`, which is a critical prerequisite for `map_lines`, as evidenced by the voided candidate.  

**Applicability:**  
- **Rule:** `map_lines` cannot be applied without `dictionary_attached`.  
- **Exception:** If `dictionary_attached` is present, `map_lines` may still fail due to unresolved data mapping conflicts (untested).  

**Trajectory Reference:**  
- **ID:** `R16`  
- **Failure Cause:** `map_lines` triggered a candidate void due to missing `dictionary_attached`.  

This skill highlights the necessity of prerequisite checks for tool execution, while preserving the possibility of undiagnosed data-level issues.
