---
name: expand-group-and-publish
description: |
  Execute a single group expansion (store, period, or account) and finalize with publication
---

### Expand Group and Publish
**Purpose**  
Execute a single group expansion (store, period, or account) and finalize with publication, forming the core atomic operation shared across all skills.

**When to Use**  
When the deliverable requires direct expansion of a single grouping key (`store_expanded`, `period_expanded`, or `account_expanded`) without intermediate steps like mapping or aggregation.

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- A specific grouping key (store, period, or account) to expand  
- No prerequisites like `mapped_rows` or `account_index` required for this atomic step  

**Workflow**  
1. **Expand the specified group**:  
   - Use `expand_store` for `store_expanded`  
   - Use `expand_period` for `period_expanded`  
   - Use `expand_account` for `account_expanded`  
2. **Publish**: Immediately finalize the worksheet with `publish` once the expanded group appears in `available_outputs`.  

**Verification**  
Confirm the expanded group (e.g., `store_expanded`) is in `available_outputs` before publishing. Publication succeeds only if the expanded output is valid and no prerequisites are missing for the deliverable.

**Constraints / Guardrails**  
- **Single Expansion Only**: This operation is strictly for expanding one group. Multiple expansions or additional steps (e.g., `map_lines`, `aggregate`) must be handled in separate skills.  
- **No Reusability**: Cannot be applied to workflows requiring intermediate outputs like `mapped_rows` or `store_totals`.  
- **Irreversible**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
The expanded group output (e.g., `store_expanded`) and a finalized worksheet ready for submission.
