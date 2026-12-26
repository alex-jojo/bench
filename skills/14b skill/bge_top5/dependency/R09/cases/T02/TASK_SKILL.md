<trajectory_skill id="R04">


### Skill: Dictionary Attachment for Batch Handoff

**Supported Rule**:  
When the required deliverable is `dictionary_attached` and it is missing from the worksheet, use the `load_dictionary` tool to attach the supplied account dictionary. This action fulfills the handoff requirement without unnecessary steps.

**Applicability**:  
- **Observations**: Trajectory R04 confirmed that `load_dictionary` successfully produced `dictionary_attached` when it was initially missing. Inspection steps validated the absence of the dictionary before the action and its presence afterward.  
- **Dependencies**: No prerequisites (e.g., expansions or mappings) were required for this task. The `load_dictionary` tool is independent of other operations like `expand_account` or `map_lines`.

**Unresolved Cases**:  
- **Untested Possibility**: If the dictionary were already attached via a supplier-provided batch, `load_dictionary` would be redundant and void the candidate.  
- **Evidence-Ruled-Out Possibility**: Steps involving `aggregate`, `expand_*`, or `map_lines` are unnecessary here, as the deliverable does not require processing beyond dictionary attachment.

**Alternative Explanations**:  
- The task could theoretically fail if `load_dictionary` were applied without confirming the dictionary’s absence (wasting a call). However, inspection steps (as in R04) ensure this is avoided.  

**Trajectory Reference**:  
- R04: `load_dictionary` was the sole required processing step to achieve `dictionary_attached`, validated by inspection and successful publication.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Work Order `ledger-r09-training-05`

**Supported Rule:**  
To deliver `mapped_rows` (reporting-line detail), **load the account dictionary**, **expand the account group** (to expose `source_rows`), and **apply `map_lines`**. Publication succeeds once `mapped_rows` is available.

**Applicability:**  
- **Required Prerequisites:**  
  - `dictionary_attached` (via `load_dictionary`).  
  - `source_rows` (via `expand_account`).  
  - `account_index` (supplied in `starting_stock`).  

- **Sequence:**  
  1. Load the dictionary (`load_dictionary`).  
  2. Expand the account group (`expand_account`) to unlock `source_rows`.  
  3. Map lines (`map_lines`) to produce `mapped_rows`.  
  4. Publish when `mapped_rows` is present.  

**Unresolved Cases:**  
- **Untested Possibility:** If `source_rows` were already present in `starting_stock`, `expand_account` might be unnecessary.  
- **Evidence-Ruled-Out Case:** `expand_account` is required if `source_rows` are missing (as in this trajectory).  

**Observations from Trajectory R05:**  
- `source_rows` became available after `expand_account` was applied.  
- `map_lines` succeeded only after `source_rows` were exposed.  
- Publication was accepted immediately after `mapped_rows` was produced.  

**Alternative Explanations:**  
- If `source_rows` were preloaded (not in `starting_stock`), `expand_account` might not be needed.  
- `load_dictionary` might be optional if the workbook already contains the dictionary, but this case required it.  

**Cited Trajectory:** R05 (terminal task success, 4 optimal calls).
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Account and Period Expansion for Mapping**

**Supported Rules**  
- **Prerequisite Expansion**: To generate `mapped_rows`, first expand `account` and `period` groups (via `expand_account` and `expand_period`). This unlocks `source_rows` and ensures data alignment for reporting-line assignment.  
- **Dictionary Attachment**: `load_dictionary` must precede `map_lines` to ensure account mappings are valid.  
- **Reuse Existing Outputs**: If `account_index` is in `starting_stock`, skip `index_accounts` (confirmed in this case).  
- **Direct Publication**: After `map_lines` produces `mapped_rows`, `publish` completes the order without requiring aggregation or further expansions.  

**Applicability**  
- This sequence applies when the deliverable is `mapped_rows` and `starting_stock` includes `account_index` and `store_expanded`.  
- Avoids redundant operations like `aggregate` or `expand_store` (not needed here).  

**Unresolved Cases**  
- **Untested Order Variations**: Could `expand_period` and `expand_account` be reversed? (Not ruled out; this trajectory only confirms the observed order.)  
- **Alternative Tools**: Is `load_dictionary` strictly required if `account_index` is already present? (Not tested; this case assumes it is.)  

**Cited Evidence**  
- Trajectory R10 successfully used `expand_account` → `load_dictionary` → `map_lines` → `publish` (steps 3–5).  
- `account_index` was in `starting_stock`, so `index_accounts` was unnecessary.  
- `aggregate` and `expand_store` were unused, as `mapped_rows` met the deliverable.  

**Note**: A single trajectory cannot confirm universal rules (e.g., "always expand account first"), but this pattern is consistent with the observed conditions.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Account Dictionary Attachment Dependency**

**Established Rule**:  
To successfully attach the account dictionary (`dictionary_attached`), the `index_accounts` operation must be completed first to build the account index (`account_index`). This is inferred from the failure of `load_dictionary` in trajectory **R12**, which occurred without prior execution of `index_accounts`, leading to irreversible voiding of the candidate.

**Observations**:  
- In **R12**, `load_dictionary` failed immediately after `expand_account` and `expand_period`, despite `source_rows` being available.  
- The absence of `account_index` in the available outputs suggests that `index_accounts` was never invoked, which may be a prerequisite for `load_dictionary` to function correctly.  
- The terminal outcome confirms that the task failed due to an invalid operation sequence, implying a dependency between `index_accounts` and `load_dictionary`.

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: Attaching the dictionary without first building the account index (`index_accounts`). The evidence from **R12** explicitly invalidates this sequence.  
- **Untested**: Whether `load_dictionary` could succeed if `index_accounts` is executed *after* `load_dictionary` (e.g., if the index is not strictly required upfront). This remains unresolved due to insufficient data.  

**Alternative Explanations**:  
- The failure in **R12** might stem from missing prerequisites unrelated to `index_accounts` (e.g., incomplete expansions or unmet resource constraints). However, the trajectory’s step order and the explicit voiding of the candidate strongly implicate the absence of `account_index` as the root cause.  

**Applicability**:  
This rule applies to tasks requiring `dictionary_attached` when `account_index` is not pre-supplied. Future workflows should prioritize `index_accounts` before `load_dictionary` to avoid voiding the candidate.  

**Unresolved Cases**:  
- Whether `load_dictionary` can bypass `index_accounts` under different conditions (e.g., if the dictionary is pre-linked).  
- Whether other operations (e.g., `map_lines`) might indirectly enable `load_dictionary` without `index_accounts`.  

**Cited Trajectory**:  
- **R12**: `load_dictionary` failure after `expand_account` and `expand_period`, with no prior `index_accounts`.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment Precedence

**Supported Rule:**  
To satisfy a work order requiring `dictionary_attached`, the `load_dictionary` tool must be applied **before** attempting publication. This is evidenced by the failed publication in trajectory **R19**, where the required output `dictionary_attached` was never generated despite successful expansion of the account group (`account_expanded`).

**Applicability:**  
- **Required Output Dependency:** The task success condition explicitly demands `dictionary_attached` as the deliverable.  
- **Observation:** In R19, the `publish` action failed because the worksheet lacked `dictionary_attached`, even though other outputs like `account_expanded` and `source_rows` were present.  
- **Unresolved Case:** The trajectory does not test whether `load_dictionary` would succeed if applied, as the order was terminated after the failed publication.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Ruled Out:** Publishing without `dictionary_attached` is invalid (per R19's terminal failure).  
- **Untested:** Whether `load_dictionary` would resolve the task if applied before `publish` (e.g., by attaching the dictionary).  

**Alternative Explanations Preserved:**  
- The supplier's batch might already include the dictionary, but this is not indicated in the starting_stock or available_outputs.  
- The `load_dictionary` tool might require prerequisites (e.g., `account_index`) not present in R19, but this is unverified.  

**Actionable Insight:**  
For tasks requiring `dictionary_attached`, prioritize `load_dictionary` after account expansion (`expand_account`) and before `publish`. Reuse existing outputs like `account_expanded` to avoid redundant steps.
</trajectory_skill>