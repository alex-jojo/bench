<trajectory_skill id="R03">


**Provisional Skill:**  
The trajectory demonstrates that expanding the **period**, **account**, and **store** groups in sequence (via `expand_period`, `expand_account`, `expand_store`) enables the publication of the worksheet with the required output `store_expanded`. This sequence is supported by the successful completion of the task (terminal `task_success`: true) and the alignment of the required output with the final state of the worksheet.  

**Rules Established:**  
- **`store_expanded`** is achieved by applying `expand_store` after `expand_period` and `expand_account`.  
- The publication tool (`publish`) accepts the worksheet when `store_expanded` is present, as confirmed by the terminal `publication_accepted` status.  

**Untested Possibility:**  
Expanding the **store** group first (before period/account) might also materialize `store_expanded`, but this scenario is not explored in the trajectory. The evidence does not rule out alternative expansion orders, as the tools do not specify dependencies between groups.  

**Ruled Out by Evidence:**  
- Applying `publish` without `store_expanded` (e.g., before expanding store) would fail, as the trajectory’s failed attempts (not shown) would result in `publication_rejected`.  
- Reusing previously applied operations (e.g., `expand_store` twice) voids the candidate, as per the single-use processing rule.  

**Alternative Explanations:**  
- The `store_expanded` output might be derived from aggregation (`aggregate`) or mapping (`map_lines`), but the trajectory explicitly uses `expand_store` to achieve the required state.  
- The order of expansions may not be strictly enforced by the tools, but the trajectory’s success validates this sequence as a valid path.
</trajectory_skill>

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

<trajectory_skill id="R07">


**Provisional Skill: Store Totals Publication via Dictionary, Mapping, and Aggregation**  
**Applicable Rules:**  
- **Load Dictionary**: Attaching the account dictionary is required to map source rows to reporting lines.  
- **Map Lines**: Assigning reporting lines to original postings enables aggregation by linking data to correct categories.  
- **Aggregate**: Producing `store_totals` via grouping keys (e.g., period, store) is mandatory for the deliverable.  
- **Publish**: Submitting the worksheet is triggered when `store_totals` is finalized, ensuring the output meets the "signed total per period, store, and reporting line" requirement.  

**Observations (Trajectory R07):**  
- **Step 1**: `load_dictionary` succeeded, enabling subsequent mapping.  
- **Step 2**: `map_lines` produced `mapped_rows`, critical for aggregation.  
- **Step 3**: `aggregate` generated `store_totals`, fulfilling the required output.  
- **Step 4**: `publish` was accepted, confirming the worksheet met the deliverable.  

**Tested Possibility**:  
The sequence of `load_dictionary → map_lines → aggregate → publish` is validated as effective, requiring **4 calls** (optimal per `minimum_total_calls`).  

**Untested Possibility**:  
Alternatives like `expand_account` or `expand_period` (not used in this trajectory) might also enable aggregation, but their necessity depends on the dataset’s structure. The evidence does not rule out their potential utility in other cases.  

**Alternative Explanations**:  
- `store_totals` could theoretically be derived via other aggregation methods (e.g., without mapping), but the trajectory’s success hinges on the documented steps.  
- The absence of `expand_account`/`expand_period` in this case does not preclude their use in scenarios where explicit grouping is required.  

**Citation**: Trajectory R07 (steps 1–4), terminal success (`task_success`: true, `correct_submission`: true).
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