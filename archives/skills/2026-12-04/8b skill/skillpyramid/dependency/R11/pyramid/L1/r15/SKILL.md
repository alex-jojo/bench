---
name: dependency-r11-r15
description: |
  Resolve mapping failures by ensuring prerequisite group expansion before line mapping.
---

### Resolve Mapping Dependency

**Purpose**  
Ensure `source_rows` are available for `map_lines` by first expanding required groups (account, store, or period) using the shared `expand-group-output` skill.

**When to Use**  
Use this skill when `map_lines` fails due to missing `source_rows`, which can be resolved by first expanding a group (account, store, or period) to generate necessary intermediate outputs.

**Inputs / Expected Context**  
- The worksheet contains the supplier's batch and `dictionary_attached` if needed.  
- The deliverable requires `mapped_rows` or `store_totals` but lacks `source_rows`.  
- No intermediate steps (e.g., aggregation) are required for the deliverable.  

**Workflow**  
1. **Reuse Group Expansion**:  
   ```text
   [reuse skill: expand-group-output | when: group expansion required | provides: account_expanded/store_expanded/period_expanded]
   ```  
   - Expand the required group (account, store, or period) to generate the corresponding expanded output.  
2. **Index Accounts**: Execute `index_accounts` to build the batch index linking source accounts to supplier record keys.  
3. **Map Lines**: Apply `map_lines` to assign reporting lines to original postings.  
4. **Aggregate/Verify**: If `store_totals` are needed, use `aggregate` to produce totals for the requested grouping keys.  
5. **Publish**: Finalize the worksheet with the deliverable (e.g., `mapped_rows` or `store_totals`).  

**Verification**  
- Confirm `source_rows` are available in `available_outputs` after group expansion.  
- Validate `map_lines` succeeds without voiding the candidate.  
- Ensure publication completes with the required deliverable.  

**Constraints / Guardrails**  
- Only supports expanding one group at a time (account, store, or period).  
- Requires explicit group specification in the reuse reference.  
- Does not handle workflows requiring multiple expansions or intermediate steps.  

**Output**  
- The expanded group output (`account_expanded`, `store_expanded`, or `period_expanded`) materialized on the worksheet.  
- The worksheet published with `mapped_rows` or `store_totals` fulfilled.
