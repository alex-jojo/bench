---
name: dependency-r08-r06
description: |
  Provisional Skill: Mapping Workflow for Reporting-line Detail
---

### Provisional Skill: Mapping Workflow for Reporting-line Detail

**Supported Rule**:  
When the deliverable requires `mapped_rows` (assigning reporting lines to postings), the sequence **`index_accounts` → `load_dictionary` → `map_lines` → `publish`** is sufficient to complete the task optimally, assuming prerequisites (`source_rows`, `account_expanded`, etc.) are already present in the worksheet. This path uses exactly 4 calls and meets the target output.

**Applicability**:  
- **Confirmed**: In this case, `map_lines` directly produces the required `mapped_rows`, and no further processing (e.g., `aggregate`) is needed.  
- **Untested**: Whether alternative sequences (e.g., reordering `load_dictionary` and `index_accounts`) or additional steps (e.g., expanding groups) could also achieve the goal.  

**Unresolved Cases**:  
- **Ruled Out**: Aggregation (`aggregate`) is unnecessary here because the deliverable does not require `store_totals`.  
- **Untested**: Scenarios where the worksheet lacks prerequisites (e.g., missing `source_rows`) or where the deliverable requires both `mapped_rows` and `store_totals`.  

**Observations**:  
- Trajectory **R06** successfully used 4 calls with no wasted work units, confirming the efficiency of this sequence.  
- The `inspect` tool was not needed, as the required outputs were inferred from the initial state and processing steps.  

**Alternative Explanations**:  
- If `store_totals` were required, `aggregate` would need to be applied after `map_lines`.  
- Expansions (`expand_account`, etc.) may be redundant if groups are already open in the initial worksheet.  

This skill applies to tasks with identical prerequisites and deliverables. New cases may require validation.
