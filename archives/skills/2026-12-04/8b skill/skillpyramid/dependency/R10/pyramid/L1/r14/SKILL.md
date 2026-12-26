---
name: dependency-r10-r14
description: |
  Avoid redundant operations on pre-attached resources by reusing expand-group
---

### Avoid Redundant Operations on Pre-Attached Resources

**Purpose**  
Prevent irreversible errors by reusing the `expand-group` skill to expand single groups without redundant tool applications.

**When to Use**  
- When the worksheet already contains required outputs like `dictionary_attached` or `store_expanded`.  
- Before applying tools that produce outputs already present in `available_outputs`.  

**Inputs / Expected Context**  
- The worksheet must contain preconditions (e.g., `dictionary_attached` for account expansion).  
- The target output must be one of the expanded group outputs (`store_expanded`, `period_expanded`, or `account_expanded`).  

**Workflow**  
1. [reuse skill: expand-group | when: group expansion needed | provides: expanded group output]  
   - Use `expand-group` to directly expand the required group (store, period, or account).  
2. Publish the worksheet once the expanded group meets the deliverable criteria.  

**Verification**  
- Confirm the expanded group output (e.g., `store_expanded`) is present in `available_outputs`.  
- Ensure publication succeeds after the expanded group is available.  

**Constraints / Guardrails**  
- This operation is irreversible and voids the candidate if applied after the required output is already present.  
- Requires the group to be the outermost remaining group in the worksheet.  
- Cannot be used for aggregated outputs (`store_totals`) or mapped rows (`mapped_rows`).  

**Output**  
- The expanded group output (`store_expanded`, `period_expanded`, or `account_expanded`) directly satisfies the deliverable.
