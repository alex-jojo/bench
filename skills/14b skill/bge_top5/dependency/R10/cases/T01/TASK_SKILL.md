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

<trajectory_skill id="R12">


### Provisional Skill: Load Dictionary Before Indexing Accounts

**Observations from Trajectory R12**  
- The `index_accounts` operation failed (voided the candidate) when executed without first attaching the account dictionary via `load_dictionary`.  
- The required output `account_index` was never completed, despite expanding `account_expanded` and `source_rows`.  
- The `load_dictionary` tool was not used in the sequence, suggesting a missing prerequisite for `index_accounts`.  

**Established Rule**  
To produce the `account_index`, the account dictionary must be attached to the workbook using `load_dictionary` before invoking `index_accounts`. This ensures the mapping of source accounts to supplier keys is possible.  

**Untested Possibility**  
The trajectory does not confirm whether `index_accounts` could succeed if `load_dictionary` were executed first.  

**Evidence-Ruled-Out Case**  
The failure of `index_accounts` when `dictionary_attached` was absent rules out the possibility that `index_accounts` can function without the dictionary.  

**Alternative Explanations**  
- The `source_rows` might have contained sufficient metadata, but the evidence does not support this.  
- The `expand_account` step may have been insufficient without the dictionary.  

**Applicability**  
This rule applies to tasks requiring `account_index` as a deliverable. Future steps must prioritize `load_dictionary` before `index_accounts`.  

**Unresolved Cases**  
- Whether `load_dictionary` is required for other operations (e.g., `map_lines`).  
- If the dictionary is already present in the base worksheet (not tested here).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Account Index Handoff Workflow

**Supported Rules:**
- **Expand Account First:** To generate the `account_index`, the `expand_account` tool must be applied first to expose `source_rows` (observed in trajectory R19, step 2). This unlocks the prerequisite data for indexing.
- **Index Accounts Next:** After obtaining `source_rows`, the `index_accounts` tool must be executed to produce the required `account_index` output (missing in R19, leading to publication failure).
- **Publish Only When Ready:** Publication succeeds only when the `account_index` is present in `available_outputs` (R19 failed because this output was ungenerated).

**Applicability:**
- This sequence applies to work orders targeting `account_index` delivery. The trajectory confirms that skipping `index_accounts` (as in R19) results in incomplete output, invalidating publication.

**Unresolved Cases:**
- **Alternative Paths?** The evidence does not rule out other dependencies (e.g., `load_dictionary` or `map_lines`). However, R19’s failure occurred before these tools were invoked, so their relevance remains untested.
- **Resource Constraints?** The trajectory used 4 calls but the minimum was 3. It is unclear if skipping `inspect` (step 3) or reordering steps could reduce calls without error.

**Key Observations:**
- Trajectory R19: `expand_account` succeeded (step 2), but `account_index` was absent when `publish` was attempted (step 4). This establishes that `index_accounts` is a mandatory intermediate step.
</trajectory_skill>