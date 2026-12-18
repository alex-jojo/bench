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

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment and Publication Workflow  
**Supported Rule**: When the target deliverable requires `dictionary_attached`, the `load_dictionary` tool must be executed before `publish` to satisfy the required output. This is confirmed by trajectory **R09**, where loading the dictionary (step 3) produces the necessary output, enabling successful publication (step 4).  

**Observations**:  
- The initial worksheet lacked `dictionary_attached`, but after applying `load_dictionary`, it became available (step 3).  
- Publishing immediately after loading the dictionary was accepted (step 4), indicating the workflow meets the deliverable.  

**Untested Possibility**:  
- Could `dictionary_attached` be achieved without `load_dictionary` in other contexts? **Evidence rules this out** in this instance, as `load_dictionary` is the only tool producing this output.  

**Alternative Explanations**:  
- If `dictionary_attached` were already present in starting_stock, this workflow would not apply.  
- Other tools (e.g., `index_accounts`) might interact with the dictionary, but this trajectory does not explore such dependencies.  

**Applicability**: Valid for cases requiring `dictionary_attached` as the sole deliverable, but not generalizable to workflows with additional outputs (e.g., `mapped_rows` or `store_totals`).
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**"To produce `mapped_rows`, first expand the period (`expand_period`), index accounts (`index_accounts`), expand the store (`expand_store`), then map lines (`map_lines`). Publish once `mapped_rows` is available."**

---

### Observations & Applicability:  
1. **Established Dependencies**:  
   - The trajectory successfully generated `mapped_rows` after sequentially applying `expand_period`, `index_accounts`, `expand_store`, and `map_lines`.  
   - The starting_stock included `account_expanded` and `dictionary_attached`, eliminating the need for `expand_account` or `load_dictionary` in this case.  

2. **Ruled Out Alternatives**:  
   - The trajectory did **not** require `expand_account` or `load_dictionary`, as these outputs were already present in `starting_stock`. This rules out their necessity for this specific instance.  

3. **Unresolved Cases**:  
   - If `account_expanded` were absent, `expand_account` might be required. However, this scenario is untested here.  
   - The order of `expand_period` and `expand_store` could vary, but the observed sequence worked. Other permutations might also be valid.  

---

### Constraints:  
- **Applicability**: Valid only when `account_expanded` and `dictionary_attached` are already available in `starting_stock`.  
- **Work Unit Efficiency**: The sequence used 5 calls (minimum possible) and 3 work units, aligning with optimal resource usage.  
- **Publication**: Requires `mapped_rows` to be the sole unmet deliverable before invoking `publish`.  

**Cite**: Trajectory `R10` (success, 5 calls, 1.0 efficiency).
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