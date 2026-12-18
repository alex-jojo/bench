---
name: dependency-r03-r06
description: |
  Assign reporting lines to original postings using group expansion and mapping workflows
---

### Provisional Skill: Reporting-Line Assignment Workflow with Group Expansion  
**Purpose**  
Assign reporting lines to original postings using a standardized group expansion process followed by dictionary loading, account indexing, and line mapping.

**When to Use**  
Use this skill when you need to produce `mapped_rows` as the deliverable. It assumes the base worksheet is prepared and requires group expansion (via `expand-group`) before proceeding with mapping.

**Inputs / Expected Context**  
- The worksheet must contain the base worksheet and any required preconditions (e.g., `dictionary_attached` for account expansion).  
- A target group (store, account, or period) must be specified for expansion.  

**Workflow**  
1. [reuse skill: expand-group | when: group expansion needed | provides: expanded group output]  
2. Validate the expanded group output (e.g., `store_expanded`, `account_expanded`, or `period_expanded`) is available in `available_outputs`.  
3. Load the account dictionary using `load_dictionary` to attach the dictionary to the workbook.  
4. Build the account index linking source accounts to supplier record keys using `index_accounts`.  
5. Assign reporting lines to each original posting using `map_lines` to produce `mapped_rows`.  
6. Publish the worksheet with `publish` once `mapped_rows` is available.  

**Verification**  
Check that the expanded group output (e.g., `store_expanded`) is present in `available_outputs` after step 2. Confirm `mapped_rows` is available before publishing.  

**Constraints / Guardrails**  
- This skill is limited to workflows requiring group expansion as a prerequisite.  
- The `expand-group` skill must be applied first; reordering or omitting it will void the candidate.  
- The expansion tool must be applied directly; combining with other tools (e.g., `aggregate`, `inspect`) is outside the scope of this workflow.  

**Output**  
The final worksheet contains `mapped_rows` as the deliverable, with all required group expansions and mappings completed.
