<trajectory_skill id="R01">


### Provisional Skill: Expand Store Group for Store Key Materialization

**Supported Rule**:  
When the required deliverable is `store_expanded` (e.g., "Hand off the worksheet with the store key materialized on its records"), **expanding the store group** using `expand_store` is sufficient to generate the needed output. This is evidenced by trajectory **R01**, where `expand_store` was called once, producing `store_expanded` in the available outputs, followed by a successful `publish`.

**Applicability**:  
- **Observations**: In R01, `store_expanded` was initially missing but became available after `expand_store` was executed. The subsequent `publish` succeeded, confirming that the required output was met.  
- **Dependencies**: No other operations (e.g., `map_lines`, `aggregate`) were required for this task, as the deliverable did not involve mapping or aggregation.  

**Unresolved Cases**:  
- **Untested Possibilities**: The trajectory does not rule out scenarios where additional steps (e.g., `load_dictionary` or `index_accounts`) might be required if the worksheet lacked account-related metadata.  
- **Limitations**: This rule applies only when `store_expanded` is the sole required output and no nested group expansions (e.g., `expand_account`, `expand_period`) are mandated. A single example cannot confirm universal applicability.  

**Alternative Explanations**:  
- If the worksheet already contained `store_expanded` via the supplier’s batch, skipping `expand_store` might be valid. However, R01 explicitly required generating it, so the skill emphasizes proactive expansion.  

**Cited Evidence**:  
- Trajectory R01: `expand_store` → `store_expanded` → `publish` (success).  
- Terminal outcome: `task_success` with `correct_submission` after `store_expanded` was available.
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

<trajectory_skill id="R06">


### Provisional Skill: **Index, Load, Map, Publish Sequence for Reporting-line Detail**

**Supported Rule**:  
When the required deliverable is *mapped_rows* (assigning reporting lines to postings), the necessary steps are:  
1. **Index accounts** (`index_accounts`) to link source accounts to supplier records.  
2. **Load the dictionary** (`load_dictionary`) to attach the account dictionary to the workbook.  
3. **Map lines** (`map_lines`) to assign reporting lines to source postings.  
4. **Publish** (`publish`) once `mapped_rows` is available.  

**Applicability**:  
This sequence applies when:  
- `source_rows` is present (as in starting_stock).  
- `account_index` and `dictionary_attached` are prerequisites for `map_lines`.  
- No prior expansions (e.g., `account_expanded`, `period_expanded`) are required for mapping.  

**Observations from Trajectory R06**:  
- `index_accounts` and `load_dictionary` were required to enable `map_lines`.  
- `map_lines` produced `mapped_rows`, satisfying the deliverable.  
- Publication succeeded after these steps, confirming the workflow.  

**Untested Possibilities**:  
- Could `map_lines` bypass `index_accounts` if `account_index` was pre-existing? (Not ruled out here.)  
- Might `load_dictionary` be optional if the dictionary was already attached? (Ruled out here, as `dictionary_attached` was initially missing.)  

**Reservations**:  
This rule is provisional and specific to this instance. Alternative paths (e.g., reusing prior expansions or pre-indexed data) may exist in other cases.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Optimal Workflow for Store Close Schedule

**Supported Rules:**
- **Load dictionary first** to attach the account dictionary, enabling subsequent mapping operations.  
- **Map lines** to generate `mapped_rows` as a prerequisite for aggregation.  
- **Aggregate** directly to produce `store_totals` if `mapped_rows` and grouping keys are already available (no need to expand groups).  
- **Publish** immediately after aggregation completes, as the required output (`store_totals`) is met.  

**Applicability:**  
This sequence applies when the starting stock includes `source_rows`, `account_expanded`, `period_expanded`, and `store_expanded`, eliminating the need for expansion steps. The trajectory **R07** confirms this workflow achieves the deliverable in **4 optimal calls** (load, map, aggregate, publish).  

**Unresolved Cases:**  
- **Untested possibilities:** Whether expanding groups (e.g., `expand_store`) could be used as an alternative if `store_expanded` were missing.  
- **Evidence rules out:** The necessity of expanding groups, indexing accounts, or inspecting when starting stock already provides required outputs.  

**Alternative Explanations:**  
Other orderings (e.g., inspecting first) might be valid but were not tested here. The success of R07 depends on the assumption that `mapped_rows` and grouping keys are sufficient for aggregation without further expansion.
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