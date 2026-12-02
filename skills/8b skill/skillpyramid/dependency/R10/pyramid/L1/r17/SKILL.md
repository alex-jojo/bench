---
name: dependency-r10-r17
description: |
  Ensure correct tool ordering for mapped_rows deliverables while reusing group expansion capabilities via expand-group.
---

### Purpose  
Guarantee `map_lines` is applied after `index_accounts` and `load_dictionary` (if needed), while safely reusing group expansion operations via `expand-group`.

### When to Use  
- When the deliverable is `mapped_rows` and requires `map_lines` after prerequisite indexing.  
- When group expansion operations (`store_expanded`, `period_expanded`, or `account_expanded`) are needed as part of the workflow.  

### Inputs / Expected Context  
- The worksheet must contain `index_accounts` or `load_dictionary` (if applicable).  
- The target output must be `mapped_rows` or a group expansion (`store_expanded`, `period_expanded`, or `account_expanded`).  

### Workflow  
1. **Precondition Check**: Verify `index_accounts` is applied and `load_dictionary` is attached if `mapped_rows` is the deliverable.  
2. **Group Expansion (if needed)**:  
   [reuse skill: expand-group | when: group expansion required | provides: direct group expansion]  
3. **Map Lines**: Execute `map_lines` after all prerequisites are satisfied.  
4. **Aggregate (if applicable)**: Use `aggregate` only if `store_totals` is explicitly required.  
5. **Publish**: Submit the worksheet once the deliverable (`mapped_rows` or expanded group) is confirmed.  

### Verification  
- Confirm `mapped_rows` or expanded group output is in `available_outputs`.  
- Validate `map_lines` executes after required preconditions.  

### Constraints / Guardrails  
- `aggregate` must not be applied prematurely to avoid voiding the candidate.  
- `expand-group` must be used for group expansions to maintain atomicity.  
- Cannot be used for aggregated outputs (`store_totals`) without explicit requirement.  

### Output  
- The deliverable `mapped_rows` or an expanded group (`store_expanded`, `period_expanded`, `account_expanded`) as specified.
