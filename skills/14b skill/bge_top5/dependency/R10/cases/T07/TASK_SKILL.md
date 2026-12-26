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

<trajectory_skill id="R08">


### Provisional Skill: Account Expansion Enables Source Rows

**Observations from Trajectory R08:**  
- Expanding the account group (`expand_account`) generated the `source_rows` required for the deliverable.  
- `source_rows` became available in `available_outputs` *after* `expand_account` was executed, enabling successful publication.  
- Expanding store (`expand_store`) and period (`expand_period`) alone did not produce `source_rows`, but were prerequisites for account expansion (indirectly).  

**Supported Rule:**  
To fulfill a deliverable requiring `source_rows`, expanding the account group is necessary. This step unlocks the original postings needed for the worksheet.  

**Applicability:**  
- When the required output is `source_rows` and it is missing from the starting stock, use `expand_account` to generate it.  
- Avoid redundant expansions (e.g., `expand_store` or `expand_period` without account expansion) unless the deliverable explicitly requires those groupings.  

**Unresolved Cases:**  
- Whether `source_rows` could be generated via alternative paths (e.g., mapping or aggregation) remains untested.  
- The necessity of expanding store/period first is unconfirmed; this trajectory succeeded without testing their independence.  

**Evidence Rules Out:**  
- Expanding store or period alone suffices to produce `source_rows` (noted in `available_outputs` after `expand_account`, not earlier).  

**Alternative Explanations Preserved:**  
- Other sequences (e.g., `expand_account` first) might also work, but this trajectory confirms account expansion is critical.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: `map_lines` requires `source_rows` from `expand_account` to produce `mapped_rows` for deliverables needing reporting-line assignment.

**Observations from Trajectory R10:**
- `expand_account` (Step 3) generated `source_rows`, a prerequisite for `map_lines` (Step 4) to produce `mapped_rows`, which fulfilled the deliverable.
- `index_accounts` (Step 2) and `expand_period` (Step 1) were performed but not required for this specific deliverable (their outputs were unused).
- `publish` succeeded only after `mapped_rows` was available, confirming it as the final required output.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Untested:** Whether `expand_store` or `aggregate` could indirectly contribute to `mapped_rows` (not tested here).
- **Ruled Out:** Expanding `period` or indexing accounts was unnecessary for this task, as their outputs were not used in the successful path.

**Applicability:**
- This rule applies when the deliverable explicitly requires `mapped_rows` and `source_rows` are not already present in `starting_stock`.
- Alternative paths (e.g., using pre-indexed accounts) remain untested and should not be assumed.
</trajectory_skill>