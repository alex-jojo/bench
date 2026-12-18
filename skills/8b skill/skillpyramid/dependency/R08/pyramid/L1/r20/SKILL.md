---
name: dependency-r08-r20
description: |
  Provisional Skill: Direct Publication of Source Rows After Group Expansion
---

### Provisional Skill: Direct Publication of Source Rows After Group Expansion

#### **Supported Rules**  
1. **Group Expansion Necessity**: Expanding the `account` and `store` groups is sufficient to unlock the `source_rows` output, which meets the deliverable requirement of "one original posting per row with period, store, source account, and signed amount."  
   - **Applicability**: When `source_rows` is listed as the required output and `period_expanded` is already in `starting_stock`, expanding `account` and `store` groups directly enables `source_rows` availability.  
   - **Evidence**: In trajectory `R20`, `source_rows` appeared in `available_outputs` after step 3 (expanding `store`). This suggests that `source_rows` is a derived output of the expanded groups, bypassing the need for intermediate steps like `map_lines` or `aggregate`.  

2. **Avoid Unnecessary Processing**: Steps such as `map_lines` and `aggregate` are not required if the deliverable (`source_rows`) is already available via group expansion.  
   - **Applicability**: If `source_rows` is present in `available_outputs` after group expansions, further processing (e.g., mapping or aggregation) is redundant and increases call count.  
   - **Evidence**: Trajectory `R20` included `map_lines` and `aggregate` before publication, which likely contributed to the rejected submission (`task_success`: false).  

3. **Publication Timing**: Publish immediately after unlocking the required output (`source_rows`) to minimize calls and avoid irreversible failures.  
   - **Applicability**: If `source_rows` is available and meets the deliverable criteria, publication should occur without additional processing.  
   - **Evidence**: Trajectory `R20` attempted publication after unnecessary steps, leading to a rejected submission. Direct publication after group expansion (step 3) would have been optimal.  

#### **Unresolved Cases**  
- **Alternative Explanation for `source_rows` Availability**: The appearance of `source_rows` after expanding `store` might depend on the interplay between `account_index` and `period_expanded`, which were already in `starting_stock`. Further testing is needed to confirm if all deliverables are satisfied by `source_rows` alone.  
- **Irreversible Failures**: While the trajectory did not encounter irreversible failures, the rejection of publication (`publication_rejected`) highlights that even non-fatal errors (e.g., missing outputs) can invalidate submissions.  

#### **Key Takeaway**  
This trajectory demonstrates that group expansions (`expand_account`, `expand_store`) can directly unlock the required output (`source_rows`), making subsequent steps like `map_lines` or `aggregate` unnecessary. The skill emphasizes prioritizing direct publication when deliverables are already available, avoiding redundant processing.

### Workflow  
1. [reuse skill: expand-group-to-materialize-key | when: expand account | provides: account_expanded]  
2. [reuse skill: expand-group-to-materialize-key | when: expand store | provides: store_expanded]  
3. **Verify** `source_rows` is available in `available_outputs` via group expansion.  
4. **Publish** `source_rows` immediately to meet deliverable requirements.  

### Inputs / Expected Context  
- `period_expanded` in `starting_stock` to unlock `source_rows` via group expansion.  
- `account_index` and `dictionary_attached` must be available for group expansion.  

### Verification  
Confirm `source_rows` is present in `available_outputs` and matches the deliverable criteria. If expansion fails, the candidate is voided.  

### Constraints / Guardrails  
- **Single-use**: Reuse the `expand-group-to-materialize-key` skill only once per group.  
- **Prerequisites**: Ensure `account_index` and `dictionary_attached` are available before expansion.  
- **Irreversibility**: Failed expansions permanently void the candidate.
