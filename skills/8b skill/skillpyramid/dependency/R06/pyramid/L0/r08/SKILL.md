---
name: dependency-r06-r08
description: |
  Provisional Skill: **Expanding Account, Period, and Store Groups to Access Source Rows**
---

### Provisional Skill: **Expanding Account, Period, and Store Groups to Access Source Rows**

**Supported Rules:**  
1. **Expansion Sequence:** To access `source_rows` for publication, expand `account`, `period`, and `store` groups in sequence. This sequence is necessary to unlock the required output, as evidenced by trajectory R08.  
2. **Prerequisite Availability:** The starting_stock must include `account_index` and `dictionary_attached` to ensure the expanded groups can resolve the source rows.  
3. **Optimal Efficiency:** This approach achieves the deliverable in 4 calls (minimum total calls), as confirmed by the terminal outcome (`actual_calls` = `minimum_total_calls`).  

**Applicability:**  
- Valid when the target requires `source_rows` and the starting_stock includes `account_index` and `dictionary_attached`.  
- Assumes the source rows are nested within the expanded groups (not requiring `map_lines` or `aggregate`).  

**Unresolved Cases:**  
- **Alternative Paths:** If `source_rows` are not available after expansion, additional steps like `map_lines` or `load_dictionary` might be required.  
- **Dependency Conflicts:** If expanding a group is already voided by prior operations, this sequence could fail.  

**Cited Evidence:**  
- Trajectory R08: Expanding `account`, `period`, and `store` groups directly enabled `source_rows` availability, leading to successful publication.  
- Terminal feedback confirms `success_and_optimal` with `necessary_output_process_score` = 1.0.  

**Note:** This skill does not generalize to all scenarios. For example, if the deliverable required aggregated totals (`store_totals`), `aggregate` would be needed instead.
