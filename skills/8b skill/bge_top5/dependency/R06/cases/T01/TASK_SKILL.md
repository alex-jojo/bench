<trajectory_skill id="R04">


### Skill: Account Index Generation and Publication  
**Supported Rule**: If the required output `account_index` is missing from `available_outputs`, apply the `index_accounts` tool. After generating `account_index`, inspect to confirm its presence, then publish the worksheet.  
**Applicability**: Valid when the deliverable explicitly requires `account_index` and `dictionary_attached` is already present.  
**Unresolved Cases**:  
- **Untested Possibility**: If multiple grouping expansions (e.g., `expand_store`) are needed alongside `index_accounts`, this rule does not address those dependencies.  
- **Evidence Rules Out**: Expanding `account`, `period`, or `store` groups is unnecessary in this case, as the trajectory succeeds without them.  
**Observations**:  
- Trajectory `R04` confirms that `index_accounts` directly produces `account_index` (step 2), which satisfies the deliverable.  
- Publication succeeds (step 4) only after `account_index` is available, validating the dependency chain.  
- The episode uses 4 calls (inspect, index_accounts, inspect, publish), exceeding the minimum of 2 calls, indicating suboptimal efficiency but correct logic.  

This rule prioritizes direct generation of the required output and avoids unnecessary steps, preserving alternative explanations for more complex scenarios.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Reporting-line Assignment via Dictionary and Indexing  
**Supported Rule**: To achieve the target output `mapped_rows` for reporting-line detail, the sequence **`load_dictionary` → `index_accounts` → `map_lines`** is required, followed by `publish`. This sequence ensures prerequisites are met: the dictionary is attached, account indexes are built, and mappings are applied before final submission.  

**Applicability**: Valid when the target deliverable explicitly requires `mapped_rows` and the starting_stock includes `source_rows`, `account_expanded`, `period_expanded`, and `store_expanded`. The workflow assumes no missing prerequisites (e.g., `dictionary_attached` or `account_index` are not already present).  

**Unresolved Cases**:  
- **Alternative Order**: Could `index_accounts` be performed before `load_dictionary`? The evidence rules this out here, as `load_dictionary` was necessary to produce `dictionary_attached`, a prerequisite for `index_accounts` (implicit in the tool dependencies).  
- **Skipped Steps**: If `load_dictionary` is omitted, `index_accounts` would fail (no dictionary to link accounts). Similarly, omitting `index_accounts` would prevent `map_lines` from assigning reporting lines.  

**Citation**: Trajectory `R06` (success) confirms this sequence works. No conflicting trajectories are provided.  

**Caution**: This rule applies to this instance only. Other workflows might vary if starting_stock or tool availability differ.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: **Expanding Account, Period, and Store Groups to Access Source Rows**

**Supported Rules:**  
1. **Expansion Sequence:** To access `source_rows` for publication, expand `account`, `period`, and `store` groups in sequence. This sequence is necessary to unlock the required output, as evidenced by trajectory R08.  
2. **Prerequisite Availability:** The starting_stock must include `account_index` and `dictionary_attached` to ensure the expanded groups can resolve the source rows.  
3. **Optimal Efficiency:** This approach achieves the deliverable in 4 calls (minimum total calls), as confirmed by the terminal outcome (`actual_calls` = `minimum_total_calls`).  

**Applicability:**  
- Valid when the target requires `source_rows` and the starting_stock includes `account_index` and `dictionary_attached`.  
- Assumes the source rows are nested within the expanded groups (not requiring `map_lines` or `aggregate`).  

**Unresolved Cases:**  
- **Alternative Paths:** If `source_rows` are not available after expansion, additional steps like `map_lines` or `load_dictionary` might be required.  
- **Dependency Conflicts:** If expanding a group is already voided by prior operations, this sequence could fail.  

**Cited Evidence:**  
- Trajectory R08: Expanding `account`, `period`, and `store` groups directly enabled `source_rows` availability, leading to successful publication.  
- Terminal feedback confirms `success_and_optimal` with `necessary_output_process_score` = 1.0.  

**Note:** This skill does not generalize to all scenarios. For example, if the deliverable required aggregated totals (`store_totals`), `aggregate` would be needed instead.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Dictionary Attachment as a Prerequisite for Indexing Accounts**

**Supported Rule:**  
Before invoking `index_accounts`, the `load_dictionary` tool must be applied to attach the account dictionary to the workbook. This is necessary to establish the linkage between source accounts and supplier record keys.

**Applicability:**  
This rule applies when the target deliverable requires an `account_index` and the `dictionary_attached` output is not yet present on the worksheet. It resolves the dependency gap identified in trajectory R12, where the `index_accounts` step failed due to missing prerequisites.

**Observations:**  
- **Trajectory R12** failed at `index_accounts` (step 4) with a `candidate_void` status, indicating the operation was voided due to missing prerequisites.  
- The `dictionary_attached` output was not present in the `available_outputs` list at the time of the failed step, as `load_dictionary` was never called.  
- The `source_rows` became available after `expand_store` (step 3), but this alone was insufficient to satisfy `index_accounts` requirements.  

**Unresolved Cases:**  
- **Alternative Prerequisites:** While this trajectory rules out `dictionary_attached` as the sole missing prerequisite, other untested dependencies (e.g., `mapped_rows` or `account_expanded` state) could theoretically affect `index_accounts`.  
- **Order of Operations:** The sequence of expanding groups (`expand_period`, `expand_store`) may interact with `index_accounts` in ways not yet observed, but the failure here confirms that `load_dictionary` is critical.  

**Caveats:**  
- A single failure does not confirm a universal "always" rule; other trajectories might succeed without `load_dictionary` under different conditions.  
- This rule is specific to the "Account index handoff" work order and may not generalize to all indexing tasks.  

**Citation:**  
Trajectory ID: `R12` (failed due to missing `dictionary_attached` when invoking `index_accounts`).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Prerequisite Ordering for Mapping and Aggregation**

**Supported Rule**:  
`map_lines` requires `account_index` as a prerequisite. If `account_index` is not present, invoking `map_lines` will void the candidate, as observed in trajectory R16 (step 4). This rules out the possibility of executing `map_lines` independently of `index_accounts`.  

**Applicability**:  
This rule applies when the target deliverable depends on mapped rows (`mapped_rows`) and store totals (`store_totals`). It is critical to first execute `index_accounts` to establish the batch index linking source accounts to supplier records before invoking `map_lines`.  

**Unresolved Cases**:  
- **Alternative Explanation**: Could `map_lines` have succeeded if `account_expanded` (already present) was used instead of `account_index`? The evidence does not confirm this, as the failure occurred during `map_lines`, and `account_expanded` is not explicitly tied to the mapping process in tool descriptions.  
- **Untested Possibility**: If `index_accounts` is skipped and `map_lines` is executed with incomplete data, the outcome may vary depending on external data dependencies not captured in the trajectory.  

**Observations**:  
- Trajectory R16 failed at step 4 due to a voided candidate after `map_lines`, despite `dictionary_attached` (from `load_dictionary`) being present.  
- `account_index` was initially missing (listed in `initially_missing_outputs`) and never executed, confirming its necessity as a prerequisite for `map_lines`.  

**Conclusion**:  
The sequence `index_accounts → map_lines → aggregate` is mandatory for success. Deviating from this order risks voiding the candidate, as demonstrated in R16.
</trajectory_skill>