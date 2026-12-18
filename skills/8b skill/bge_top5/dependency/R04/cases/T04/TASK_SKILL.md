<trajectory_skill id="R01">


### Provisional Skill: Store Expansion Sufficiency  
**Rule:** If the required output is `store_expanded`, expanding the store group directly satisfies the deliverable, enabling publication without additional steps.  
**Applicability:** Valid when the target output is explicitly `store_expanded` and no other grouping (e.g., account, period) is required.  
**Unresolved Cases:**  
- **Untested Possibility:** If nested group expansions (e.g., store → period) are needed, this rule may not apply.  
- **Evidence Rules Out:** Trajectory R01 shows that `expand_store` alone produces `store_expanded`, making further expansions or mappings unnecessary for this specific target.  

**Observations:**  
- Trajectory R01 achieved success by expanding the store group (`expand_store`) and publishing immediately, bypassing steps like `map_lines` or `aggregate`.  
- The terminal outcome confirms `store_expanded` was sufficient for the deliverable, with no need for intermediate mappings or aggregations.  

**Alternative Explanations:**  
- Other workflows might require `expand_store` followed by additional operations (e.g., `aggregate` for totals), but this case demonstrates that `store_expanded` alone meets the requirement.  
- The absence of `source_rows` or `mapped_rows` in the final state suggests the base worksheet already contained necessary data, avoiding the need for mapping.  

This skill is context-specific to the "Store handoff" task and does not generalize to all scenarios requiring grouping expansions.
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

<trajectory_skill id="R07">


### Provisional Skill: Store Totals Publication Workflow  
**Supported Rules**:  
1. **Dependency Chain**: `load_dictionary` → `map_lines` → `aggregate` → `publish` is required to produce `store_totals` for publication.  
   - Observations from trajectory **R07** confirm that `load_dictionary` (step 1) and `map_lines` (step 2) must precede `aggregate` (step 3), which generates `store_totals`. Skipping any step voids the workflow (as per tool semantics).  
2. **Publication Trigger**: `publish` is valid only when `store_totals` exists in `available_outputs` (confirmed in step 4 of R07).  

**Applicability**:  
- Applies to work orders requiring grouped totals (e.g., "Deliver one signed total per period, store and reporting line").  
- Assumes `starting_stock` includes `source_rows`, `account_expanded`, `period_expanded`, and `store_expanded`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `expand_account/period/store` precede `load_dictionary`? Trajectory R07 does not test this, but tool descriptions state expansions open "outermost remaining groups," suggesting they may be optional or reorderable.  
- **Prerequisite Overlap**: If `account_index` is missing, does `map_lines` fail? R07’s success implies `account_index` was already available in `starting_stock`.  

**Citations**:  
- Trajectory **R07** (ID: ledger-r04-training-07) demonstrates a successful 4-call workflow with `store_totals` as the final output.  
- Tool semantics explicitly prohibit reusing operations or applying missing prerequisites, aligning with the observed step sequence.  

**Note**: This skill is provisional and cannot generalize to cases where `starting_stock` lacks critical outputs (e.g., missing `account_index` or `source_rows`).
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