---
name: dependency-r10-r15
description: |
  Validate prerequisites for mapping operations using expand-group for group expansion
---

### Provisional Skill: **Prerequisite Validation for Mapping Operations**

**Supported Rule**:  
Before applying `map_lines`, ensure `source_rows` are available. This requires validating that necessary group expansions (via `expand-group`) have been completed, as seen in trajectory R15.

**Applicability**:  
This rule applies when `map_lines` is required to assign reporting lines, but `source_rows` are not present in `available_outputs`. It is critical in workflows where `map_lines` depends on unprocessed source data or incomplete group expansions.

**Inputs / Expected Context**  
- The worksheet must contain the necessary preconditions for group expansion (e.g., `dictionary_attached` for account expansion).  
- The `expand-group` skill must have been applied to expand the required group (store, period, or account).  

**Workflow**  
1. [reuse skill: expand-group | when: group expansion is required | provides: store_expanded/period_expanded/account_expanded]  
2. Verify the expanded group output (e.g., `store_expanded`) is available in `available_outputs`.  
3. Confirm `source_rows` are present before applying `map_lines`.  
4. If prerequisites are met, proceed with `map_lines`; otherwise, void the candidate.  

**Verification**  
- Confirm the expanded group output (e.g., `store_expanded`) is present in `available_outputs`.  
- Ensure `source_rows` are available before `map_lines` is applied.  
- Validate that publication succeeds after prerequisites are satisfied.  

**Constraints / Guardrails**  
- This operation is irreversible and voids the candidate if applied after the required output is already present.  
- Requires the group to be the outermost remaining group in the worksheet.  
- Cannot be used for aggregated outputs (`store_totals`) or mapped rows (`mapped_rows`).  
- Failure to validate prerequisites (e.g., missing `source_rows`) terminates the order.  

**Output**  
- The expanded group output (`store_expanded`, `period_expanded`, or `account_expanded`) from `expand-group`, ensuring `source_rows` are available for subsequent `map_lines` operations.
