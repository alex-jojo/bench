---
name: dependency-r08-r10
description: |
  **Provisional Skill: Reporting-Line Assignment Workflow**
---

**Provisional Skill: Reporting-Line Assignment Workflow**  
The trajectory establishes that the required output `mapped_rows` is achieved by sequentially applying `expand_account`, `load_dictionary`, `expand_store`, and `map_lines`, followed by `publish`. This sequence is supported by the successful completion of each step and the terminal `publication_accepted` status.  

**Rules Established:**  
1. **Account and Store Expansion**: `expand_account` and `expand_store` must be applied before `map_lines` to generate `account_expanded` and `store_expanded`, which are prerequisites for mapping lines.  
2. **Dictionary Attachment**: `load_dictionary` is required to link source accounts to supplier records, as evidenced by its inclusion in the tool order and successful execution.  
3. **Publication Trigger**: `publish` is valid once `mapped_rows` is generated, as confirmed by the terminal `correct_submission` and `task_success`.  

**Un-tested Possibility**:  
An alternative pathway could omit `expand_account` or `expand_store` if the `account_index` (from starting stock) suffices for mapping. However, the trajectory’s success depends on `account_expanded` and `store_expanded`, which are produced by the respective tools, ruling out this alternative.  

**Alternative Explanation**:  
The `map_lines` tool might theoretically function without `expand_account`/`expand_store` if the worksheet already contains sufficient contextual data (e.g., `source_rows`). However, the trajectory’s reliance on `account_expanded` and `store_expanded` indicates that expansion is necessary for the mapping step, leaving this possibility unverified.  

**Applicability**:  
This workflow is applicable when the deliverable requires assigning reporting lines to source accounts, given the need for account/store context and dictionary linkage. Resolved cases include the mandatory use of `expand_account`, `load_dictionary`, and `map_lines`. Unresolved cases involve potential alternative dependencies not tested in this trajectory.
