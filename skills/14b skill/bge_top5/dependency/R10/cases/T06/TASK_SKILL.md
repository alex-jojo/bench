<trajectory_skill id="R01">


### Provisional Skill: Store Expansion for Handoff Deliverables

**Supported Rule:**  
If the required deliverable is `store_expanded`, the `expand_store` operation is necessary to materialize the store key on records. This operation directly produces the required output without prerequisite dependencies beyond the base worksheet.

**Applicability:**  
- Observed in trajectory **R01**, where `expand_store` was applied to achieve `store_expanded`, enabling successful publication.  
- No other operations (e.g., `map_lines`, `aggregate`) were required for this specific deliverable.  

**Unresolved Cases:**  
- **Untested Possibility:** Whether `expand_store` could be skipped if the base worksheet already contained `store_expanded` (not confirmed here).  
- **Evidence-Ruled-Out Possibility:** Operations producing unrelated outputs (e.g., `mapped_rows`, `store_totals`) were unnecessary for this task, as their absence did not block publication.  

**Alternative Explanations Preserved:**  
- The trajectory included redundant inspections (`inspect` steps) that did not affect the outcome but increased call count. Future tasks should prioritize direct execution of required operations (e.g., `expand_store` → `publish`) to minimize calls.  

**Key Constraint:**  
A single example (R01) does not confirm that `expand_store` is universally required for all `store_expanded` deliverables. Further validation is needed for edge cases (e.g., nested groups, missing prerequisites).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Indexing, Expanding, and Mapping for Reporting-Line Assignment

**Supported Rules:**  
- To deliver `mapped_rows` (reporting-line detail), **`index_accounts`** must first be executed to link source accounts to supplier records.  
- **`expand_account`** is required to expose `source_rows`, a prerequisite for **`map_lines`**.  
- **`map_lines`** directly produces the required `mapped_rows` output.  
- Publication succeeds only after all dependencies are satisfied and `mapped_rows` is available.  

**Applicability:**  
This sequence applies when the target deliverable explicitly requires assigning reporting lines to source accounts, and the starting stock includes `dictionary_attached` but not `source_rows` or `mapped_rows`.  

**Unresolved Cases:**  
- Whether `load_dictionary` is required before `index_accounts` (not tested here, as `dictionary_attached` was in starting_stock).  
- Alternative paths if `source_rows` were already available without `expand_account`.  

**Evidence from Trajectory R05:**  
- `index_accounts` → `account_index` (necessary for mapping).  
- `expand_account` → `source_rows` (prerequisite for `map_lines`).  
- `map_lines` → `mapped_rows` (directly satisfies the deliverable).  
- Publication succeeded after all steps, confirming the workflow.  

**Untested Possibility:**  
- Could `expand_store` or `aggregate` be skipped if the deliverable does not require store-level totals? (Not ruled out here.)  

**Ruled Out by Evidence:**  
- Skipping `index_accounts` or `expand_account` would leave `source_rows` or `account_index` missing, blocking `map_lines` (as seen in the trajectory's step-by-step success).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Dictionary-Index-Mapping Workflow**

**Supported Rule**:  
When the deliverable requires `mapped_rows` (reporting-line assignment to source accounts), the sequence **`load_dictionary` → `index_accounts` → `map_lines` → `publish`** is sufficient if the worksheet already contains `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`). This path avoids unnecessary expansions and leverages pre-existing prerequisites.

**Applicability**:  
- Confirmed by trajectory **R06**, where these steps completed the task in 4 calls (optimal).  
- `load_dictionary` and `index_accounts` establish account mappings, enabling `map_lines` to assign reporting lines.  
- Publication succeeded immediately after `map_lines`, indicating no further processing was needed for this deliverable.

**Unresolved Cases**:  
- **Untested Possibilities**: Could `expand_account` or `expand_period` be required if the worksheet lacks pre-expanded groups? (Not tested here.)  
- **Evidence-Ruled-Out**: Trajectory R06 shows that `aggregate` and `expand_store` are unnecessary for this deliverable, as their outputs (`store_totals`, `store_expanded`) were not required.  

**Alternative Explanations Preserved**:  
- Other sequences (e.g., reordering `index_accounts` and `load_dictionary`) might also work.  
- The necessity of pre-existing expanded groups (`account_expanded`, etc.) is not universally tested here.  

**Observation Citations**:  
- Trajectory R06 steps 1–4 confirm the workflow’s validity.  
- Terminal outcome: `task_success` with `correct_submission` and `qualified_call_efficiency` of 1.0.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Index, Map, Aggregate for Store Totals**

**Supported Rule**:  
To deliver `store_totals`, first index accounts (`index_accounts`), then map lines (`map_lines`), and finally aggregate (`aggregate`). This sequence ensures prerequisites are met:  
- `index_accounts` creates `account_index` (required for mapping).  
- `map_lines` produces `mapped_rows` (required for aggregation).  
- `aggregate` generates `store_totals` (the deliverable).  

**Applicability**:  
This applies when `account_index` and `mapped_rows` are initially missing, as in trajectory **R07** (observed steps 1–3). The starting_stock included expanded groups but not the processed outputs needed for aggregation.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` or `load_dictionary` affect this sequence? (Not ruled out here; trajectory R07’s success did not require them.)  
- **Evidence-Ruled-Out**: Expansions (`expand_*`) were unnecessary here because their outputs (`account_expanded`, etc.) were already in starting_stock.  

**Alternative Explanations**:  
Other trajectories might require expansions or different ordering if prerequisites are missing. This rule is provisional and specific to cases where `account_index` and `mapped_rows` are not preloaded.  

**Cited Trajectory**: R07 (steps 1–4, terminal success).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Work Order `ledger-r10-training-18`

**Supported Rule:**  
To achieve the required output `account_expanded` (materializing original source account codes), the **`expand_account`** tool must be applied. This is inferred from the work order's target and the fact that `account_expanded` is explicitly listed as the required output. The trajectory shows that the publication failed despite expanding `store` and `period`, which do not produce `account_expanded`.

**Observations Establishing Applicability:**  
- The work order explicitly requires `account_expanded` as the deliverable.  
- In trajectory **R18**, the agent expanded `store` and `period` (producing `store_expanded` and `period_expanded`) but did not apply `expand_account`, leading to a failed publication. This confirms that the required output was unmet without using `expand_account`.

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `expand_account` would succeed if applied (e.g., if prerequisites like `account_index` or `dictionary_attached` are already present).  
- **Ruled Out:** Expanding `store` or `period` fulfills the requirement for `account_expanded` (trajectory R18 explicitly shows this does not occur).

**Alternative Explanations Preserved:**  
- The agent may have misordered steps (e.g., applying `expand_account` earlier).  
- The `account_index` or `dictionary_attached` might have been incomplete, but this is not confirmed by the trajectory.  

**Key Takeaway:**  
The required output `account_expanded` can only be achieved by applying `expand_account`. Other expansions (e.g., `store`, `period`) do not fulfill this requirement.
</trajectory_skill>