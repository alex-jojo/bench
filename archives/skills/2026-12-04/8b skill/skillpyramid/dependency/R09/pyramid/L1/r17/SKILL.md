---
name: dependency-r09-r17
description: |
  Ensure group expansion precedes aggregation by reusing expand-group for required group type
---

### Provisional Skill: Tool Ordering Dependency for Aggregation with Expand Group Reuse

**Rule**: [reuse skill: expand-group | when: group expansion required | provides: expanded group output] ensures the target group (store, period, or account) is expanded before executing `map_lines`, which is a prerequisite for `aggregate`. This prevents premature aggregation and candidate voids.

**Applicability**: Valid when the deliverable requires aggregation (`store_totals`) and the workflow includes `map_lines`, `aggregate`, and group expansion (e.g., `store_expanded`, `period_expanded`, or `account_expanded`). Requires confirmation via `inspect` that the group is not already expanded.

**Unresolved Cases**:  
- If `expand-group` is performed after `aggregate`, could it still validate the workflow? (Untested in this trajectory.)  
- Could `load_dictionary` and `expand-group` be reordered without affecting the outcome? (Not evaluated here.)  

**Cited Evidence**:  
- Trajectory R17 failed at step 4 when `aggregate` was applied prematurely, resulting in a candidate void.  
- The initial `starting_stock` included `account_index` but not `mapped_rows`, confirming that `map_lines` is mandatory for aggregation.  

**Workflow**:  
1. [reuse skill: expand-group | when: group expansion required | provides: expanded group output]  
2. Execute `map_lines` to produce `mapped_rows`.  
3. Use `aggregate` to generate `store_totals` from `mapped_rows`.  

**Verification**:  
- Confirm `inspect` shows the expanded group output (e.g., `store_expanded`) before `map_lines`.  
- Validate `aggregate` succeeds after `map_lines` completes.  

**Constraints / Guardrails**:  
- `expand-group` must precede `map_lines` to avoid voiding the candidate.  
- Only valid group types (store, period, account) may be expanded via `expand-group`.  
- If the group is already expanded, `expand-group` is skipped.
