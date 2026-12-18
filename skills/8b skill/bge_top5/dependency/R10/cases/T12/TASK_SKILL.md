<trajectory_skill id="R04">


### Provisional Skill: Direct Account Index Generation  
**Supported Rule**: If the `dictionary_attached` and `base_worksheet` are already available, the `index_accounts` tool can be applied directly to produce `account_index` without requiring intermediate expansions (e.g., `expand_account`, `expand_period`, `expand_store`) or mappings (`map_lines`).  

**Applicability**:  
- **Valid in this case**: The trajectory confirms that `index_accounts` succeeded immediately after `inspect`, bypassing expansions and mappings. The `dictionary_attached` (supplied in `starting_stock`) and `base_worksheet` (preloaded) provided the necessary prerequisites.  
- **Untested possibility**: If `dictionary_attached` were missing, `load_dictionary` would be required first. However, this scenario is not ruled out here, as the current evidence only validates the case where the dictionary is already present.  

**Evidence Rules Out**:  
- Expansions (e.g., `expand_account`) are unnecessary when the `index_accounts` tool can directly process the preloaded `base_worksheet` and `dictionary_attached`.  
- Mappings (`map_lines`) are not required here, as the target output (`account_index`) does not depend on source rows or reporting lines.  

**Unresolved Cases**:  
- If the `base_worksheet` or `dictionary_attached` were absent, additional steps (e.g., `load_dictionary`, `expand_account`) might be needed. This remains untested in the provided trajectory.  
- The skill does not address cases where multiple grouping keys (e.g., store, period) require aggregation (`aggregate`) after indexing.  

**Citation**: Trajectory `R04` demonstrates the validity of this rule, with `index_accounts` producing the required `account_index` in 2 calls (steps 2–4), avoiding unnecessary expansions or mappings.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Mapped Rows Generation via Indexing and Expansion

**Supported Rules:**  
1. **Prerequisite Order:** To produce `mapped_rows`, first execute `index_accounts` to build the account index, then `expand_account` to open the account group. This sequence ensures the necessary data linkage and structure for mapping.  
2. **Final Publication:** Once `mapped_rows` is generated, use `publish` to submit the worksheet, as it meets the deliverable requirement.  

**Applicability:**  
- Valid when `account_expanded` is initially missing (as in this trajectory) and `dictionary_attached` is already available.  
- Requires `source_rows` to be present for mapping (implied by the tool's dependency).  

**Unresolved Cases:**  
- **Alternative Paths:** If `account_expanded` were already available, `expand_account` might be skipped. However, this trajectory rules out skipping it due to its absence in `starting_stock`.  
- **Other Expansions:** The success here does not confirm whether `expand_period` or `expand_store` are always required, as they were pre-supplied in this case.  

**Citation:**  
Trajectory `R05` demonstrates that the sequence `index_accounts → expand_account → map_lines → publish` achieves the target output under the given conditions. The evidence excludes alternative paths that omit `expand_account` when it is initially missing.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting-line Assignment Workflow  
**Rule:** To deliver `mapped_rows` for reporting-line detail, **load the dictionary** (`load_dictionary`) first to attach the account dictionary, then **index accounts** (`index_accounts`) to link source accounts to supplier keys, followed by **mapping lines** (`map_lines`) to assign reporting lines. Finally, **publish** the worksheet once `mapped_rows` is generated.  

**Applicability:** This sequence is required **if the dictionary is not already attached** (as in the trajectory `R06`, where `dictionary_attached` was initially missing). It assumes the starting stock includes `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  

**Untested Possibility:** If the dictionary is already attached (e.g., via prior steps or supplier data), `load_dictionary` may be skipped. However, this trajectory rules out skipping `index_accounts` or `map_lines` in this context.  

**Alternative Explanations:**  
- If `account_index` or `mapped_rows` are already present, steps may be reordered or omitted.  
- The order of `expand_account`, `expand_period`, and `expand_store` might vary without affecting the final output, as they are independent legal operations.  

**Citation:** Trajectory `R06` demonstrates success with this sequence, achieving the target in 4 calls. The terminal outcome confirms `mapped_rows` was valid and accepted for publication.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Mapped Rows  
**Supported Rule**: To produce `mapped_rows` for a reporting-line detail task, the sequence of operations `expand_period`, `index_accounts`, `expand_account`, `map_lines`, and `publish` must be executed in that order. This sequence ensures all prerequisites (e.g., `period_expanded`, `account_index`, `account_expanded`) are available for `map_lines` to assign reporting lines.  

**Observations**:  
- The trajectory successfully achieved the target output (`mapped_rows`) by following this order, validated by the terminal success (`task_success`: `true`, `correct_submission`: `true`).  
- Intermediate steps (e.g., `expand_period` unlocking `source_rows`, `index_accounts` creating `account_index`) align with tool dependencies described in the public interface.  

**Untested Possibility**: Alternative sequences (e.g., `expand_account` before `expand_period`) might also work, but this trajectory does not test or rule out such variations.  

**Unresolved Case**: The synthetic nature of the trajectory (marked `synthetic`: `true`) means this rule applies to the specific instance but cannot be generalized as an "always" rule. Other configurations may require different steps.  

**Citation**: Trajectory `R10` (steps 1–5) demonstrates this sequence as effective under the given conditions.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **"Map Lines and Aggregate Before Publishing"**

**Supported Rules:**  
1. **Index Accounts First:** Begin with `index_accounts` to establish the batch index (`account_index`), which is a prerequisite for mapping.  
2. **Expand Required Groups:** Expand `period` and `account` groups (`expand_period`, `expand_account`) to unlock necessary data layers.  
3. **Map Lines:** Use `map_lines` to assign reporting lines to original postings, generating `mapped_rows`.  
4. **Aggregate Totals:** Apply `aggregate` to compute totals (`store_totals`) for the requested grouping keys.  
5. **Publish Only After Completing Required Outputs:** Ensure `source_rows` (or its prerequisite `mapped_rows`) and `store_totals` are available before calling `publish`.  

**Observations from Trajectory R20:**  
- The sequence `index_accounts → expand_period → expand_account → map_lines → aggregate → publish` was executed, but publication failed.  
- `source_rows` appeared in available outputs after step 3 (`expand_account`), yet the final `publish` step was rejected. This suggests **either**:  
  - **Unresolved Case:** `source_rows` might not be the correct required output (e.g., `mapped_rows` or another step was missing).  
  - **Untested Possibility:** `expand_store` or additional steps (e.g., `load_dictionary`) could be required to finalize the worksheet.  

**Evidence Rules Out:**  
- The trajectory’s failure does not invalidate the sequence of steps (e.g., `map_lines` and `aggregate` were performed).  
- The presence of `source_rows` in step 3 indicates it is not inherently tied to `map_lines` or `aggregate`.  

**Alternative Explanations:**  
- The required output might be `mapped_rows` instead of `source_rows`, or `source_rows` requires additional processing (e.g., `expand_store`).  
- The publication rejection could stem from missing prerequisites (e.g., `dictionary_attached` or `store_expanded` not being fully utilized).  

**Applicability:**  
This skill applies to workflows requiring mapping and aggregation but **does not guarantee success** due to untested dependencies (e.g., `expand_store` or output naming conventions). Always verify required outputs via `inspect` before publishing.
</trajectory_skill>