<trajectory_skill id="R05">


**Provisional Skill:**  
The trajectory establishes that the sequence of `index_accounts`, `expand_period`, `map_lines`, and `publish` successfully produces the required output `mapped_rows` for the "Reporting-line detail" task. Observations confirm that each step completes without irreversible failure, and the final `publish` is accepted, validating the workflow.  

**Rules Established:**  
- **Necessity of `map_lines`:** The `mapped_rows` output is only generated when `map_lines` is applied after `index_accounts` and `expand_period`, as evidenced by the trajectory’s successful completion.  
- **No Failure in Key Steps:** The `index_accounts`, `expand_period`, and `map_lines` operations are confirmed to be valid and non-voided, with no prerequisites missing (e.g., `dictionary_attached` and `source_rows` are available).  

**Untested Possibility:**  
An alternative path could involve using `expand_account` or `expand_store` instead of `expand_period`, though the trajectory’s success suggests that `expand_period` is sufficient for this task. However, the evidence does not rule out scenarios where store or account-level expansions might be required for other deliverables.  

**Ruled-Out Explanation:**  
The use of `aggregate` or `store_expanded` is unnecessary here, as the task does not require grouping totals or store-level data. The trajectory’s success hinges on `map_lines` directly assigning reporting lines, not aggregation.  

**Alternative Explanation:**  
While `expand_period` was used, the absence of `period_expanded` in the initial `starting_stock` does not invalidate the workflow, as the tool’s execution dynamically expands the period group. This implies that the tool’s output is contingent on the worksheet’s state, not pre-existing data.
</trajectory_skill>

<trajectory_skill id="R06">


**Provisional Skill:**  
**"Assign reporting lines to source accounts via dictionary loading, indexing, and mapping."**  

**Observations establish:**  
- The sequence `load_dictionary → index_accounts → map_lines` produces `mapped_rows` (required output) with 100% success in this trajectory.  
- `publish` was accepted after `mapped_rows` was generated, confirming the worksheet met the deliverable.  

**Untested possibility vs. ruled-out:**  
- **Ruled out:** Using `aggregate` or `expand_*` tools (e.g., `store_expanded`) before `map_lines` would violate the "only missing processing needed" rule, as these are unrelated to reporting-line assignment.  
- **Untested:** Alternative mappings (e.g., using `map_lines` without `index_accounts`) could theoretically work, but this trajectory confirms `index_accounts` is necessary for valid mappings.  

**Alternative explanations preserved:**  
- The success of `map_lines` might depend on the dictionary's structure, which is not fully specified here.  
- `publish` could fail in other cases due to missing prerequisites (e.g., `dictionary_attached` not being present), but this trajectory confirms all dependencies were met.  

**Applicability:**  
This skill applies to work orders requiring reporting-line assignment when a dictionary and account index are available.
</trajectory_skill>

<trajectory_skill id="R10">


**Provisional Skill:**  
The trajectory demonstrates that expanding the store group (`expand_store`), indexing accounts (`index_accounts`), expanding the period group (`expand_period`), and mapping lines (`map_lines`) in sequence suffices to produce the required output `mapped_rows` for the "Reporting-line detail" work order. This sequence avoids the need for `expand_account` and directly achieves the deliverable via `map_lines`, validated by successful publication (`publish`).  

**Observations Establish:**  
- **Confirmed Rule:** `map_lines` produces `mapped_rows` when preceded by `index_accounts`, `expand_store`, and `expand_period`.  
- **Applicability:** The required output (`mapped_rows`) is achieved in 5 calls (minimum total calls: 5), with no irreversible failures.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Whether `expand_account` is required for `map_lines` (not used in this trajectory).  
- **Ruled Out:** `expand_account` is unnecessary here, as `map_lines` succeeds without it, per the terminal success.  

**Alternative Explanations:**  
- The order of `expand_store` before `index_accounts` might not be strictly required, but the trajectory’s sequence is valid.  
- The absence of `expand_account` does not invalidate the result, as the required output is achieved via `map_lines` with available inputs.  

**Trajectory ID:** `R10`  
**Key Outputs:** `mapped_rows` (published), `store_expanded`, `period_expanded`, `account_index`.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill:  
**Applying the `index_accounts` tool after the supplier's batch has been processed voids the candidate.**  

**Observations Establish:**  
- The `index_accounts` operation was applied in step 4, but it caused a **candidate void** (terminal state: `candidate_voided`: true).  
- The supplier's batch was already present in the worksheet (`starting_stock` included `base_worksheet` and `account_expanded`).  
- The task required delivering the `account_index`, but the operation failed, indicating a conflict between the supplier's batch and the tool's application.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Ruled-Out:** The `index_accounts` tool cannot be applied if the supplier's batch has already provided the necessary data (e.g., `account_expanded`). This is confirmed by the voided candidate, as reapplying the tool after the supplier's batch is invalid.  
- **Untested:** Whether the `index_accounts` tool could be applied without the supplier's batch (e.g., using only `account_expanded` and `source_rows`) remains unexplored. The task explicitly requires using the supplier's batch, so this scenario is not applicable here.  

**Alternative Explanations:**  
- The failure might stem from missing prerequisites (e.g., `source_rows` or `store_expanded`), but the terminal state attributes the void to the `index_accounts` operation itself, not missing inputs.  
- The tool's single-use rule (voiding the candidate if applied after supplier processing) is the primary evidence, not an unmet dependency.  

**Applicability:**  
- This rule applies to workflows where the supplier's batch is already present and the `index_accounts` tool is used to generate the `account_index`. Reapplication of `index_accounts` after the supplier's batch is invalid.  

**Trajectory ID:** R12  
**Key Step:** Step 4 (`index_accounts`) caused a candidate void, confirming the rule.
</trajectory_skill>

<trajectory_skill id="R17">


**Provisional Skill:**  
After indexing accounts (`index_accounts`), the required output `mapped_rows` must be generated via `map_lines` rather than `aggregate`.  

**Observations Establish:**  
- The trajectory attempted `aggregate` after `index_accounts`, which resulted in a **candidate void** (`operation.status`: "candidate_void").  
- The required output `mapped_rows` is produced by `map_lines`, not `aggregate` (as `aggregate` generates `store_totals`).  
- The initial `dictionary_attached` and `account_index` are correctly available, but `map_lines` was not executed.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Using `aggregate` to generate `mapped_rows` (though `aggregate` produces `store_totals`, not `mapped_rows`).  
- **Ruled Out:** `aggregate` cannot fulfill the target deliverable (`mapped_rows`), as its output (`store_totals`) is unrelated to the task.  

**Alternative Explanations:**  
- The failure to use `map_lines` might stem from missing prerequisites (e.g., unprocessed `source_rows` or unexpanded groups like `store_expanded`).  
- The `aggregate` failure could also reflect a misalignment between the task’s grouping keys and the available data.  

**Applicability:**  
This skill applies to work orders requiring `mapped_rows` as the deliverable, where `aggregate` is irrelevant. Always prioritize `map_lines` after `index_accounts` and ensure `dictionary_attached` is present.
</trajectory_skill>