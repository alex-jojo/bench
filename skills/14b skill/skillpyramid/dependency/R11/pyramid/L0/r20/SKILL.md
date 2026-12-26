---
name: dependency-r11-r20
description: |
  Provisional Skill: **Expand Store and Period Groups to Enable Source Rows**
---

### Provisional Skill: **Expand Store and Period Groups to Enable Source Rows**

**Supported Rule**:  
To deliver the required `source_rows` output, the `expand_store` and `expand_period` operations must be performed. These expansions unlock the `source_rows` data, which is explicitly listed as a required output in the work order. The trajectory confirms that `source_rows` becomes available after `expand_store` (step 2) and `expand_period` (step 3) are completed. 

**Applicability**:  
This rule applies when the deliverable explicitly requires `source_rows` and no further processing (e.g., mapping or aggregation) is mandated. The evidence from trajectory **R20** shows that `source_rows` is available mid-processing, but the agent proceeded with unnecessary steps (`map_lines`, `aggregate`), which increased call count and led to a failed publication. 

**Unresolved Cases**:  
- **Untested Possibility**: Publishing immediately after `expand_period` (step 3) might have succeeded, as `source_rows` was already available. This would reduce calls from 6 to 3 (steps 2–3).  
- **Evidence-Ruled-Out Possibility**: The `map_lines` and `aggregate` operations were not required for the deliverable. The `source_rows` output meets the task’s target of "one original posting per row with its period, store, source account, and signed amount" without further processing.  

**Caveats**:  
A single trajectory cannot confirm that `source_rows` **always** suffices for publication. Alternative explanations (e.g., hidden dependencies on `mapped_rows` or `store_totals`) remain possible but are inconsistent with the work order’s stated requirements.
