---
name: dependency-r11-r06
description: |
  Reporting-Line Assignment Workflow with Group Expansion Reuse
---

### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rule**: When the target deliverable is `mapped_rows` (original postings with reporting lines), the sequence `load_dictionary → index_accounts → map_lines → publish` is sufficient if the starting_stock includes pre-expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  

**Applicability**: Valid when the supplier’s batch already contains required expanded groups and the dictionary is not yet attached.  

**Observations**:  
- `load_dictionary` (Step 1) attaches the dictionary, enabling `index_accounts` (Step 2) to link source accounts to supplier keys.  
- `map_lines` (Step 3) generates `mapped_rows`, fulfilling the deliverable.  
- `publish` (Step 4) accepts the worksheet as valid, confirming no further processing is needed.  
- The expanded groups are assumed to be materialized via the `expand-group-output` skill, ensuring prerequisite availability.  

**Untested Possibility**: If pre-expanded groups were missing, steps like `expand_account` might be required, but this trajectory rules out such a need.  

**Alternative Explanation**: The absence of `expand_account`/`expand_period` in the tool order suggests these were already available in `starting_stock`, avoiding redundant calls.  

**Citation**: Trajectory `R06` (terminal `task_success`: true, `minimum_total_calls`: 4, `actual_calls`: 4).

## Inputs / Expected Context  
- The required expanded groups (`account_expanded`, `period_expanded`, `store_expanded`) must be available, produced by [reuse skill: expand-group-output | when: expanded groups needed | provides: account_expanded, store_expanded, period_expanded].  
- The worksheet must contain the supplier's batch and any prerequisite outputs (e.g., `dictionary_attached` if needed).  
- No intermediate steps (e.g., mapping, indexing, or aggregation) are required for the deliverable.  

## Workflow  
1. **Load Dictionary**: Attach the account dictionary to enable account indexing.  
2. **Index Accounts**: Link source accounts to supplier record keys using the dictionary.  
3. **Map Lines**: Assign reporting lines to original postings, generating `mapped_rows`.  
4. **Publish**: Submit the worksheet as valid, confirming the deliverable is fulfilled.  

## Verification  
- Confirm `mapped_rows` appears in `available_outputs`.  
- Validate publication succeeds with no missing prerequisites or errors.  

## Constraints / Guardrails  
- Assumes expanded groups are already materialized via `expand-group-output`.  
- Does not handle workflows requiring multiple expansions or intermediate steps.  
- The expanded output must be the sole deliverable; additional outputs are not supported.  

## Output  
- `mapped_rows` materialized on the worksheet.  
- The worksheet published with the deliverable fulfilled.
