<trajectory_skill id="R04">


### Provisional Skill: Dictionary Handoff Efficiency  
**Rule**: When the required output is `dictionary_attached` and the starting stock includes `base_worksheet` and `account_index`, load the dictionary (`load_dictionary`) and publish immediately.  
**Applicability**: Valid for work orders where the deliverable is solely the dictionary attachment, and no additional processing (e.g., expansion, mapping, aggregation) is required.  
**Unresolved Cases**:  
- **Untested Possibility**: If other outputs (e.g., `mapped_rows`, `store_totals`) are required, this sequence might fail.  
- **Evidence Rules Out**: Steps like `expand_account` or `map_lines` are unnecessary here, as the trajectory succeeds without them.  
**Observations**:  
- Trajectory `R04` confirms that `load_dictionary` alone achieves the required output, enabling publication in 2 calls (vs. the minimum 2 calls).  
- The `inspect` steps verify the presence of prerequisites (`base_worksheet`, `account_index`) before loading the dictionary.  
**Note**: This rule is specific to the "dictionary handoff" task and does not generalize to workflows requiring additional processing steps.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Mapping Requires Dictionary and Period Expansion**

**Supported Rules:**  
1. **Load the dictionary** (`load_dictionary`) first to attach the account dictionary, which is a prerequisite for mapping.  
2. **Expand the period group** (`expand_period`) if `source_rows` are missing, as this action retrieves the necessary source data for mapping.  
3. **Map lines** (`map_lines`) after ensuring the dictionary is loaded and `source_rows` are accessible via period expansion.  
4. **Publish** the worksheet once `mapped_rows` is generated, as it meets the deliverable requirement.  

**Applicability:**  
This sequence is valid when the required output is `mapped_rows`, and `source_rows` are not directly available in the starting stock. It assumes that period-grouped data is necessary to unlock `source_rows`, and that the dictionary must be attached before mapping.  

**Unresolved Cases:**  
- **Alternative expansions:** If `source_rows` were under a different group (e.g., account or store), expanding that group might be required instead of the period group. This trajectory does not test such scenarios.  
- **Missing prerequisites:** If `load_dictionary` or `expand_period` fails, the workflow would terminate, but this case does not explore such failures.  

**Observations from Trajectory R05:**  
- The steps `load_dictionary` → `expand_period` → `map_lines` → `publish` succeeded in producing `mapped_rows` with 4 calls, matching the optimal minimum.  
- The evidence rules out the need for expanding account/store groups in this instance, as they were already present in starting_stock.  

**Caveat:**  
This skill is provisional and applies specifically to cases where `source_rows` are period-grouped and require expansion. Other configurations may demand different steps.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Mapping Workflow for Reporting Lines

**Supported Rules:**  
To produce `mapped_rows` for the target deliverable, the following sequence is valid:  
1. **Expand account** (`expand_account`) to unlock account-level data.  
2. **Load the dictionary** (`load_dictionary`) to attach the account dictionary for mapping.  
3. **Expand period** (`expand_period`) to access period-specific context.  
4. **Map lines** (`map_lines`) using the dictionary and expanded groups to assign reporting lines.  
5. **Publish** (`publish`) once `mapped_rows` is achieved.  

**Applicability:**  
This sequence works when:  
- The `account_index` (from `starting_stock`) is already available.  
- The task requires assigning reporting lines to source accounts, not aggregated totals.  
- No store expansion (`expand_store`) is needed for this specific deliverable.  

**Unresolved Cases:**  
- **Alternative order:** Could `expand_period` precede `expand_account`? The evidence does not rule this out, as the task succeeded with the current order.  
- **Missing prerequisites:** If `dictionary_attached` is absent, `map_lines` fails (as seen in the trajectory’s initial missing outputs).  
- **Store expansion:** The trajectory omitted `expand_store`, but the task succeeded. This does not confirm it is unnecessary in all cases.  

**Observations:**  
- The trajectory’s success validates the sequence but does not generalize to all scenarios.  
- `mapped_rows` is the sole required output, so aggregation (`aggregate`) or store expansion (`store_expanded`) is irrelevant here.  
- The `load_dictionary` step is critical, as its absence would prevent `map_lines` from operating.  

**Caveats:**  
- This rule applies to tasks requiring `mapped_rows` with existing `account_index` and no store-level aggregation.  
- A failed publication (e.g., missing `mapped_rows`) could result from skipped steps like `expand_period` or unattached dictionaries.  

**Trajectory Reference:**  
Trajectory `R10` demonstrates this workflow, achieving the target in 5 calls without voiding the candidate.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**Load the dictionary before mapping lines to generate `mapped_rows`.**  

#### Observations:  
1. **Necessary Dependency**: The `load_dictionary` tool must be executed first to attach the account dictionary, as it is a prerequisite for `map_lines` (which produces `mapped_rows`). The trajectory confirms this by showing `dictionary_attached` becomes available after `load_dictionary` (step 2).  
2. **Irrelevant Step**: The `aggregate` tool was applied prematurely (step 4), but it failed because `aggregate` requires `mapped_rows` or `store_totals` as inputs, which were not yet available. This action was unnecessary for the target output (`mapped_rows`) and caused the candidate to void.  
3. **Untested Possibility**: The trajectory does not test whether `aggregate` could be used in a different order or context (e.g., after `map_lines`). However, the evidence rules out its use here due to the failed void.  
4. **Alternative Explanations**: The failure might stem from missing prerequisites (e.g., unexpanded groups like `store_expanded`), but the `load_dictionary` step was correctly executed.  

#### Applicability:  
This skill applies when the target deliverable is `mapped_rows` and the `dictionary_attached` output is required. It does **not** apply to workflows requiring `store_totals` or other aggregations.  

#### Unresolved Cases:  
- Whether `aggregate` could be valid in a different sequence (e.g., after `map_lines`).  
- Whether missing expansions (e.g., `store_expanded`) could have influenced the failure.  

#### Cited Evidence:  
- Trajectory **R17** shows `load_dictionary` succeeds (step 2), while `aggregate` fails (step 4) due to voiding.  
- The terminal outcome confirms the task failed, with `aggregate` as the first error.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill:  
**"Load the account dictionary before publishing to satisfy the 'dictionary_attached' requirement. Failure to do so results in a rejected publication, as demonstrated in trajectory R19."**

### Observations:  
- **Trajectory R19** failed to include the `load_dictionary` tool, leaving `dictionary_attached` unproduced.  
- The `publish` step was attempted prematurely, leading to a **publication rejection** (terminal `task_success`: `false`).  
- The `inspect` steps confirmed the absence of `dictionary_attached` and other required outputs (e.g., `mapped_rows`, `store_totals`) at critical points.  

### Distinguished Cases:  
- **Untested possibility**: Loading the dictionary might not always be required (e.g., if the dictionary is pre-attached).  
- **Evidence rules out**: The failure in R19 explicitly shows that omitting `load_dictionary` invalidates the deliverable, confirming its necessity in this context.  

### Applicability:  
This rule applies when the target output explicitly requires `dictionary_attached` (e.g., "dictionary handoff" work orders). It does not generalize to cases where the dictionary is already attached or where other outputs suffice.  

### Unresolved Cases:  
- If the dictionary is pre-attached (e.g., via `starting_stock`), `load_dictionary` might be redundant.  
- The order of operations (e.g., expanding groups before loading the dictionary) may vary without affecting the outcome.
</trajectory_skill>