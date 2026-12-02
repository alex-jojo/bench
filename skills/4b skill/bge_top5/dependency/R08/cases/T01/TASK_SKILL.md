<trajectory_skill id="R05">


**Provisional Skill:**  
The trajectory confirms that loading the account dictionary (`load_dictionary`), expanding the store group (`expand_store`), mapping lines (`map_lines`), and publishing (`publish`) in sequence reliably produces the required `mapped_rows` output for "Reporting-line detail" tasks. This sequence avoids unnecessary steps (e.g., `aggregate`, `index_accounts`) and leverages pre-existing outputs like `account_expanded` and `period_expanded`.  

**Observed Rules:**  
1. **Dictionary Attachment is Required:** The `load_dictionary` tool must be called first to attach the account dictionary, as its absence would prevent mapping (e.g., `dictionary_attached` is a prerequisite for `map_lines`).  
2. **Store Expansion Enables Source Rows:** `expand_store` is necessary to expose `source_rows`, which are required for mapping.  
3. **Publish After Completion:** The worksheet must be published (`publish`) once `mapped_rows` is generated to finalize the deliverable.  

**Untested Possibility:**  
Could `map_lines` function without `source_rows`? The trajectory assumes `source_rows` are available via `expand_store`, but no evidence rules out alternative mechanisms (e.g., direct sourcing from `base_worksheet`).  

**Evidence-Ruled-Out Case:**  
Using `aggregate` or `index_accounts` is unnecessary here, as the task depends on mapping original postings, not grouping totals or indexing accounts.  

**Alternative Explanation:**  
The success might depend on the pre-existing state of `account_expanded` and `period_expanded`, which could be context-specific to this work order. Other trajectories might require different tools or orderings.
</trajectory_skill>

<trajectory_skill id="R06">


**Provisional Skill:**  
The sequence of `index_accounts`, `load_dictionary`, and `map_lines` successfully generates `mapped_rows` when the worksheet contains `account_expanded`, `period_expanded`, and `store_expanded` as prerequisites. This enables the publication of the required deliverable (`mapped_rows`) with a single `publish` call, as confirmed by the terminal success.  

**Established Conditions:**  
- The `index_accounts` step builds the `account_index`, which is necessary for mapping source accounts.  
- The `load_dictionary` step attaches the account dictionary, ensuring mapping aligns with the supplier’s record keys.  
- The `map_lines` step directly produces `mapped_rows`, the required output, after prior indexing and dictionary loading.  
- The `publish` step accepts the worksheet as complete, validating that `mapped_rows` meets the deliverable criteria.  

**Untested Possibility:**  
Could `map_lines` function without the `account_index` or `dictionary_attached`? The trajectory rules this out, as the steps were performed in order, and the final `publish` succeeded only after all prerequisites were met.  

**Ruled-Out Explanation:**  
Failure to load the dictionary (`dictionary_attached`) would invalidate the mapping, but the trajectory confirms the dictionary was loaded and the mapping succeeded, eliminating this as a viable alternative.  

**Alternative Explanations:**  
- The order of `expand_account`, `expand_period`, or `expand_store` could theoretically affect mapping, but the trajectory does not test this.  
- The `aggregate` tool was unused, but its absence does not contradict the success of `map_lines` in this case.  

**Key Rule:**  
If `account_index` and `dictionary_attached` are present, `map_lines` produces `mapped_rows`, enabling `publish` with no further processing.
</trajectory_skill>

<trajectory_skill id="R08">


**Provisional Skill:**  
Expanding the period, account, and store groups is necessary to generate the required `source_rows` output, which enables successful publication of the deliverable.  

**Observations Establish:**  
- The trajectory confirms that expanding `period`, `account`, and `store` groups (steps 1–3) makes `source_rows` available in the worksheet.  
- Publishing occurs after these expansions (step 4), indicating that `source_rows` was already fulfilled by the expansions.  
- The required output (`source_rows`) was not present in the initial stock but became available after the expansions.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Whether alternative tools (e.g., `map_lines`, `aggregate`) could generate `source_rows` without expanding the three groups.  
- **Ruled-Out:** Directly publishing without expanding the groups would fail, as `source_rows` was not available initially.  

**Alternative Explanations Preserved:**  
- The `source_rows` might have been generated implicitly by the expansions, but the tool descriptions do not explicitly link `expand_store` to `source_rows`.  
- The success of the trajectory does not rule out other valid paths (e.g., using `map_lines` or `aggregate` if they were applicable).  

**Applicability:**  
This skill applies to work orders requiring `source_rows` as a deliverable, where expanding period, account, and store groups is a prerequisite for generating the output.
</trajectory_skill>

<trajectory_skill id="R09">


**Provisional Skill:**  
**"Apply `index_accounts` after expanding the store group to generate the required account index."**  

**Observations Establish:**  
- The `index_accounts` tool successfully produced `account_index` (required output) after `expand_store` was applied.  
- The terminal success (`task_success`: true) confirms the worksheet met the deliverable via `publish`, validating the correctness of the sequence: `inspect` → `expand_store` → `index_accounts` → `publish`.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Whether `expand_account` or `expand_period` is required before `index_accounts` (e.g., if account-period grouping affects indexing).  
- **Ruled Out:** The trajectory did not require additional expansions (e.g., `account_expanded` or `period_expanded` were not used), as `index_accounts` succeeded with only `store_expanded` and `source_rows` (implied from `available_outputs`).  

**Alternative Explanations:**  
- `index_accounts` might rely on `dictionary_attached` (from `load_dictionary`), but this was not used in the trajectory. However, the required output (`account_index`) was achieved without it, suggesting the tool may function independently.  
- The success could also depend on `source_rows` being pre-existing (from `starting_stock`), which aligns with the base worksheet containing the supplier's batch.  

**Applicability:**  
This skill is valid for work orders requiring an account index when the store group is already expanded and `source_rows` are available. Further testing is needed if account-period hierarchies are involved.
</trajectory_skill>

<trajectory_skill id="R10">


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
</trajectory_skill>