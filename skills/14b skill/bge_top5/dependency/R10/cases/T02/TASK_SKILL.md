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

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule:**  
When the target is to attach the account dictionary (`dictionary_attached`), the `load_dictionary` tool must be applied **after** ensuring the worksheet is in a state where the dictionary can be attached. In this case, expanding the account group (`expand_account`) was a prerequisite to generate `account_expanded` and `source_rows`, which may be necessary for the dictionary attachment process.

**Applicability:**  
- **Established by Observations (Trajectory R09):**  
  - The required output `dictionary_attached` was achieved by calling `load_dictionary` after `expand_account` (which produced `account_expanded` and `source_rows`).  
  - No prior use of `index_accounts` or `map_lines` was needed here, as the deliverable only required dictionary attachment.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `load_dictionary` could be applied directly without prior `expand_account` (if `source_rows` were already available via starting_stock).  
- **Ruled Out:** The need for `aggregate`, `map_lines`, or `index_accounts` in this specific task, as they were not required to meet the deliverable.  

**Unresolved Cases:**  
- A single example (R09) cannot confirm whether `expand_account` is universally required for `load_dictionary` or if alternative paths (e.g., pre-existing `source_rows`) could bypass it.  
- Alternative explanations (e.g., `expand_account` being a redundant step in this case) remain plausible without further evidence.  

**Preserved Alternatives:**  
- If future tasks show `load_dictionary` can succeed without `expand_account`, this rule would need revision.  
- The dependency on `expand_account` may be specific to the initial worksheet state in R09.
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

<trajectory_skill id="R13">


### Provisional Skill: Account Group Expansion Dependency

**Supported Rule**:  
Expanding an account group (`expand_account`) requires prior completion of the account index (`account_index`). In trajectory **R13**, attempting `expand_account` immediately after inspecting the worksheet failed, voiding the candidate. This suggests the absence of a prerequisite (e.g., `account_index`) or unresolved dependencies for `expand_account`.

**Applicability**:  
- **Established**: The evidence rules out expanding `account` groups without addressing prerequisites like `index_accounts` or `dictionary_attached`.  
- **Untested Possibility**: The account index might not be strictly required if the `dictionary_attached` (already in starting_stock) implicitly provides necessary mappings.  

**Unresolved Cases**:  
- Whether `index_accounts` or `load_dictionary` must precede `expand_account` is untested here.  
- Alternative paths (e.g., `map_lines` → `aggregate`) may also influence `expand_account` viability.  

**Cited Trajectory**:  
- **R13**: `expand_account` failed after `expand_store` succeeded, indicating group-specific prerequisites.  

**Action Guidance**:  
Prioritize `index_accounts` or verify `dictionary_attached` completeness before attempting `expand_account`. Avoid assuming `expand_account` is independent of other indexing steps.
</trajectory_skill>