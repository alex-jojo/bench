---
name: dependency-r10-r17
description: |
  Ensures proper sequence of operations for group expansion and publication using reusable atomic skill
---

### Order of Operations for Group Expansion and Publication  
**Purpose**  
Guarantees the correct sequence of operations when expanding a grouping key and publishing the result, leveraging the reusable `expand-group-and-publish` atomic skill.

**When to Use**  
When the deliverable requires direct expansion of a single grouping key (store, period, or account) followed by publication, without intermediate mapping or aggregation steps.

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- A specific grouping key (store, period, or account) to expand  
- No prerequisites like `mapped_rows` or `account_index` required for this atomic step  

**Workflow**  
1. **Expand and publish via shared atomic skill**:  
   [reuse skill: expand-group-and-publish | when: group expansion required | provides: direct output generation]  
   - The `expand-group-and-publish` skill handles the expansion (store, period, or account) and immediate publication based on the specified grouping key.  

**Verification**  
Ensure the expanded group output (e.g., `store_expanded`) appears in `available_outputs` and publication succeeds without prerequisites missing for the deliverable.

**Constraints / Guardrails**  
- **Single Expansion Only**: This operation is strictly for expanding one group. Multiple expansions or additional steps (e.g., `map_lines`, `aggregate`) must be handled in separate skills.  
- **No Reusability**: Cannot be applied to workflows requiring intermediate outputs like `mapped_rows` or `store_totals`.  
- **Irreversible**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
The expanded group output (e.g., `store_expanded`) and a finalized worksheet ready for submission.
