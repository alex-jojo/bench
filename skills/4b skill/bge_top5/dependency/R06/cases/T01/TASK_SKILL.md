<trajectory_skill id="R04">


**Provisional Skill:**  
The trajectory establishes that the `index_accounts` tool directly produces the required `account_index` output, which satisfies the work order's target of "Deliver the batch index linking each source account code to its supplier record key." The successful publication of `account_index` (step 4) confirms that this tool is valid under the recorded conditions.  

**Tested Possibility:**  
The use of `index_accounts` is validated by the terminal success (`task_success`: true) and the completion of the required output (`account_index`). This rules out the need for alternative tools like `aggregate` or `map_lines` in this specific case, as the task was fulfilled by a single operation.  

**Untested Possibility:**  
Other tools (e.g., `expand_account`, `load_dictionary`) could theoretically contribute to the process, but the trajectory does not include their use. The evidence does not confirm or deny whether they are redundant or required in different scenarios.  

**Alternative Explanation:**  
The success of `index_accounts` might depend on the presence of the `dictionary_attached` input (step 2), which was available in the starting stock. However, the trajectory does not explicitly test whether the tool would fail without this prerequisite, leaving it unverified.  

**Applicability Rules:**  
- `index_accounts` is applicable when the target is to generate an account index and the `dictionary_attached` input is available.  
- Publication is valid once `account_index` is produced, regardless of other outputs.  

**Unresolved Case:**  
Whether `index_accounts` can produce the index without the `dictionary_attached` input remains untested in this trajectory.
</trajectory_skill>

<trajectory_skill id="R05">


**Provisional Skill:**  
**"Assign reporting lines via index_accounts, expand_store, and map_lines when the target requires mapped_rows."**  

**Observations Establish:**  
- **Success:** The trajectory successfully completed the work order in 4 calls (minimum required), with `mapped_rows` published.  
- **Dependencies:** `index_accounts` (built the account index), `expand_store` (unlocked store data), and `map_lines` (assigned reporting lines) were critical for generating the required output.  
- **Efficiency:** No redundant steps were taken; tools like `aggregate` or `expand_period` were unnecessary for this task.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Could `expand_period` or `aggregate` have alternatively enabled the mapping?  
  - **Ruled Out:** The trajectory’s success confirms that `map_lines` directly produced `mapped_rows` without needing period or store aggregations.  
- **Alternative Explanation:** The order of `index_accounts` → `expand_store` → `map_lines` was optimal, but other valid sequences (e.g., `load_dictionary` first) could also work if the dictionary was missing.  

**Unresolved Cases:**  
- If `dictionary_attached` were absent, `map_lines` might fail, requiring `load_dictionary` first.  
- The trajectory assumes `source_rows` are present; if they were missing, `map_lines` would fail, necessitating prior steps to retrieve them.  

**Rules Supported:**  
- **Always:** `map_lines` produces `mapped_rows` when `account_index` and `store_expanded` are available.  
- **Never:** `aggregate` or `expand_period` are required for this deliverable.  
- **Conditional:** `load_dictionary` is needed if `dictionary_attached` is missing.
</trajectory_skill>

<trajectory_skill id="R06">


**Provisional Skill:**  
The trajectory establishes that loading the account dictionary (`load_dictionary`), building the account index (`index_accounts`), and mapping lines (`map_lines`) in sequence produces the required output `mapped_rows`, which satisfies the deliverable. The successful publication (`publish`) confirms this workflow is valid under the recorded conditions.  

**Established Rules:**  
- **Necessary Order:** `load_dictionary` must precede `index_accounts`, which must precede `map_lines` to generate `mapped_rows`.  
- **Publication Validity:** `publish` accepts the worksheet when `mapped_rows` is present, as confirmed by the terminal `task_success: true`.  

**Untested Possibility:**  
Could `map_lines` be applied without first building the account index (`index_accounts`)? The trajectory does not test this alternative, as the successful workflow relied on `index_accounts`.  

**Ruled Out:**  
- Missing `load_dictionary` would void the candidate (as per the public interface).  
- Skipping `index_accounts` would prevent mapping, as the tool’s description requires it for linking accounts to supplier records.  

**Alternative Explanations:**  
- The order of `expand_account`, `expand_period`, or `expand_store` might vary without affecting the final output, as these are independent of the mapping workflow.  
- The `aggregate` tool was unused, but its absence does not invalidate the task since `mapped_rows` was achieved via `map_lines`.  

**Trajectory ID:** R06  
**Observations:**  
- `dictionary_attached` and `account_index` were produced, enabling `map_lines` to generate `mapped_rows`.  
- `publish` succeeded, confirming the deliverable was met.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill:  
**Applying `index_accounts` without prior `map_lines` results in a candidate void.**  

**Observations establish:**  
- The `index_accounts` tool failed with `candidate_void` in trajectory `R12`, ending the work order.  
- The required output `account_index` was not produced, and `mapped_rows` (a potential prerequisite for `index_accounts`) was not generated.  
- The supplier’s batch included `base_worksheet` and `account_expanded`, but `account_index` was missing, indicating the operation was not pre-performed.  

**Untested possibility vs. ruled-out case:**  
- **Ruled out:** The failure was not due to the supplier pre-performing `index_accounts` (since `account_index` was missing).  
- **Untested:** The failure may stem from missing `mapped_rows` (required for `index_accounts`), as the tool’s description does not explicitly define dependencies.  

**Alternative explanations preserved:**  
- The failure could also result from an irreconcilable conflict in grouping keys (e.g., unexpanded `period` or `store` groups).  
- The tool’s single-use constraint might have invalidated the operation even if prerequisites were met.  

**Applicability:**  
- **Rule:** `index_accounts` requires `mapped_rows` to be present.  
- **Exception:** If `mapped_rows` is missing, `index_accounts` cannot proceed.  
- **Unresolved:** Whether `mapped_rows` is a hidden prerequisite or a misordered step.
</trajectory_skill>

<trajectory_skill id="R19">


**Provisional Skill:**  
The account index (`account_index`) must be explicitly generated using the `index_accounts` tool before publication.  

**Observations Establish:**  
- The trajectory failed to produce `account_index`, which is required for the deliverable.  
- After expanding `store`, the worksheet included `source_rows` and `store_expanded`, but `account_index` remained unproduced.  
- The `publish` action was rejected because the required output (`account_index`) was not completed.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested possibility:** Could `expand_store` or other expansions indirectly generate `account_index`?  
  - **Evidence rules this out:** The `index_accounts` tool is explicitly described as the only method to produce `account_index`. No other tool in the public interface generates this output.  
- **Ruled-out case:** Assuming `expand_store` or `expand_account` alone suffices for the index.  
  - **Evidence rules this out:** The trajectory confirmed that `account_index` was missing even after expanding `store`, indicating that explicit use of `index_accounts` is required.  

**Alternative Explanations:**  
- The user may have misinterpreted the tool dependencies, assuming expansions would automatically trigger indexing.  
- The `index_accounts` tool might require additional prerequisites (e.g., `dictionary_attached`), but the trajectory did not attempt it, leaving this as an unresolved case.  

**Applicability:**  
- **Rule:** `index_accounts` must be applied to generate `account_index` before `publish`.  
- **Unresolved case:** Whether `dictionary_attached` is required for `index_accounts` (not tested in this trajectory).
</trajectory_skill>