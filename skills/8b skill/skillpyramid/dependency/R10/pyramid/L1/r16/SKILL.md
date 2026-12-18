---
name: dependency-r10-r16
description: |
  Provisional Skill: **Prerequisite Dependency for `map_lines` with Group Expansion**
---

### Provisional Skill: **Prerequisite Dependency for `map_lines` with Group Expansion**

**Purpose**  
Ensure `map_lines` is executed only after required group expansions and prerequisites are met, including the use of the reusable `expand-group-and-publish` atomic operation.

**When to Use**  
When `map_lines` is part of a workflow that requires explicit group expansion (e.g., `store_expanded`, `period_expanded`, or `account_expanded`) as a prerequisite, and `account_index` must be present for successful execution.

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- A specific grouping key (store, period, or account) to expand  
- The `account_index` must be available before invoking `map_lines`  
- The `expand-group-and-publish` skill must be executed to generate the required expanded group output  

**Workflow**  
1. **Expand the required group**:  
   [reuse skill: expand-group-and-publish | when: group expansion needed | provides: store_expanded/period_expanded/account_expanded]  
   - The reused skill handles expansion via `expand_store`, `expand_period`, or `expand_account` based on the grouping key.  
2. **Verify prerequisites**:  
   - Confirm `account_index` is present in `available_outputs` before proceeding.  
3. **Execute `map_lines`**:  
   - Apply `map_lines` to assign reporting lines to original postings, ensuring no voided candidates.  

**Verification**  
- Check that `account_index` and the expanded group output (e.g., `store_expanded`) are in `available_outputs` before invoking `map_lines`.  
- Confirm `map_lines` completes without voiding the candidate.  

**Constraints / Guardrails**  
- **Single Expansion**: Only one group expansion is allowed per invocation of `expand-group-and-publish`.  
- **Prerequisite Enforcement**: `account_index` and expanded group outputs must be explicitly generated before `map_lines`.  
- **Irreversible**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
The mapped rows (`mapped_rows`) and a finalized worksheet ready for submission, assuming all prerequisites are met.
