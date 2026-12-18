---
name: dependency-r10-r15
description: |
  Map Lines Prerequisite with Group Expansion using shared operation
---

### Map Lines Prerequisite with Group Expansion  
**Purpose**  
Ensure `map_lines` can execute by first expanding a required grouping using the reusable `expand-group-and-publish` capability, then verifying `source_rows` availability before proceeding.

**When to Use**  
When `map_lines` is required but `source_rows` are not directly available, and a grouping expansion (store, period, or account) is needed to generate the prerequisite output.

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- A specific grouping key (store, period, or account) to expand  
- No prerequisites like `mapped_rows` or `account_index` required for this atomic step  

**Workflow**  
1. **Expand the specified group**:  
   [reuse skill: expand-group-and-publish | when: group expansion needed | provides: expanded group output]  
   - The shared operation handles expansion and publication of the required grouping (store, period, or account).  
2. **Verify `source_rows` availability**:  
   Confirm `source_rows` exist in `available_outputs` after the expansion.  
3. **Proceed with `map_lines`**:  
   If `source_rows` are present, invoke `map_lines` to assign reporting lines.  

**Verification**  
Confirm the expanded group (e.g., `store_expanded`) is in `available_outputs` and `source_rows` are present before invoking `map_lines`. Publication succeeds only if all prerequisites are met.  

**Constraints / Guardrails**  
- **Single Expansion Only**: This operation is strictly for expanding one group. Multiple expansions must be handled in separate steps.  
- **No Reusability**: Cannot be applied to workflows requiring intermediate outputs like `mapped_rows` or `store_totals`.  
- **Irreversible**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
The expanded group output (e.g., `store_expanded`) and a finalized worksheet ready for submission, with `source_rows` available for subsequent `map_lines` operations.
