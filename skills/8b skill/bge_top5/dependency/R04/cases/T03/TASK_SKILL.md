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

<trajectory_skill id="R06">


### Provisional Skill: **Reporting-Line Mapping Dependency Chain**

**Supported Rules:**  
1. **Indexing First:** To produce `mapped_rows`, the `index_accounts` tool must be executed first to generate `account_index`, as evidenced by the trajectory's success.  
2. **Dictionary Attachment:** The `load_dictionary` tool must precede `map_lines` to ensure the account dictionary is attached, enabling accurate reporting line assignment.  
3. **Publishing Final State:** Once `mapped_rows` is generated, `publish` can be used to submit the worksheet, as confirmed by the accepted publication in the terminal outcome.  

**Applicability:**  
This sequence applies to work orders requiring `mapped_rows` as the deliverable, provided the starting_stock includes `source_rows` and the necessary expansions (`account_expanded`, etc.) are already available.  

**Unresolved Cases:**  
- **Alternative Tool Orders:** While `aggregate` or `expand_*` tools are listed in the initial tool order, they were not used in this trajectory. Their omission may not invalidate the skill but suggests potential variability in tool selection depending on additional requirements (e.g., store-level aggregation).  
- **Missing Prerequisites:** If `account_index` or `dictionary_attached` were absent, `map_lines` would fail, but this was not observed here.  

**Citations:**  
- Trajectory `R06` demonstrates the successful execution of `index_accounts` → `load_dictionary` → `map_lines` → `publish` without conflicts.  
- Terminal feedback confirms the correct submission (`task_success`: `true`, `correct_submission`: `true`).  

**Note:** This skill is context-specific to the "Reporting-line detail" target and does not generalize to all deliverables (e.g., `store_totals` requiring `aggregate`).
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Account Index Creation via Period Expansion

**Supported Rules:**  
If `account_expanded` and `store_expanded` are available, expand the period group to obtain `source_rows`, then apply `index_accounts` to generate `account_index`. Publish the worksheet once `account_index` is produced.  

**Applicability:**  
This sequence is valid when the target deliverable is `account_index`, and `source_rows` are not directly available. The period expansion is necessary to unlock `source_rows` for indexing.  

**Unresolved Cases:**  
- If `source_rows` are already present without period expansion, this step may be redundant.  
- Alternative paths (e.g., expanding account/store first) might exist but are not tested here.  

**Evidence:**  
Trajectory `R09` confirms success by:  
1. Using `expand_period` to unlock `source_rows` (previously missing).  
2. Applying `index_accounts` to create `account_index` (required output).  
3. Publishing successfully after meeting the deliverable.  

**Excluded Possibilities:**  
- Expanding `account` or `store` again is unnecessary since they were already in `starting_stock`.  
- Directly using `index_accounts` without period expansion would fail due to missing `source_rows`.  

**Note:** This rule does not generalize to all scenarios but is valid for the recorded conditions where period expansion is required to access `source_rows`.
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

<trajectory_skill id="R20">


### Provisional Skill:  
**"If `source_rows` is available, publish the worksheet to meet the deliverable. However, additional steps like `map_lines` or `aggregate` may be required if the publication is rejected, depending on the required output's dependencies."**

---

### Observations:  
1. **`source_rows` was available after Step 3** (expanding the period group). This aligns with the target deliverable of "one original posting per row with period, store, source account, and signed amount."  
2. **Publication was rejected** in Step 6 despite `source_rows` being present, suggesting that the system may require additional processing (e.g., `map_lines` or `aggregate`) to validate the output.  
3. **Untested possibility**: The rejection might stem from missing intermediate outputs like `mapped_rows` or `store_totals`, even though the target explicitly names `source_rows`.  
4. **Evidence rules out**: The trajectory's failure does not invalidate the possibility that `source_rows` alone could suffice, as the rejection could be due to external constraints (e.g., missing metadata or formatting).  

---

### Applicability & Unresolved Cases:  
- **Applicable**: When `source_rows` is generated directly (e.g., via `expand_period`), publication may be valid.  
- **Unresolved**: Whether `map_lines` or `aggregate` are mandatory for publication, even if `source_rows` meets the deliverable. A single example (this trajectory) cannot confirm an "always" or "never" rule.  

---

### Citation:  
Trajectory **R20** shows `source_rows` becomes available after Step 3 but is not sufficient for publication, highlighting the need to preserve alternative explanations (e.g., missing prerequisites or external validation rules).
</trajectory_skill>