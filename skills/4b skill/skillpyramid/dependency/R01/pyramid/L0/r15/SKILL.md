---
name: dependency-r01-r15
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The tool `map_lines` requires the presence of `source_rows` to assign reporting lines. In the trajectory, the attempt to use `map_lines` failed due to a "candidate_void," which is irreversibly caused by the absence of `source_rows` (a prerequisite not addressed in the steps).  

**Observations:**  
- The `load_dictionary` tool was successfully applied (produced `dictionary_attached`), but `source_rows` remained missing from the available outputs.  
- The failure to apply `map_lines` confirms that `source_rows` are necessary for this operation.  

**Tested vs. Untested:**  
- **Rules out:** `map_lines` cannot be used without `source_rows` (evidence from the terminal failure).  
- **Untested:** Whether `source_rows` can be derived from other outputs (e.g., `base_worksheet` or `account_index`) or generated via an unlisted tool.  

**Alternative Explanations:**  
- The failure might also result from misalignment between the dictionary and source data, but the trajectory does not test this.  
- The `source_rows` could be implicitly available in the `base_worksheet`, but the system’s constraints prevent their reuse without explicit processing.  

**Applicability:**  
This skill applies to workflows where `map_lines` is used, requiring explicit confirmation of `source_rows` availability before execution.
