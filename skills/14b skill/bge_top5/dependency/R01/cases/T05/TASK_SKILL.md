<trajectory_skill id="R05">


### Provisional Skill: Mapping Source Rows to Reporting Lines

**Supported Rule**:  
When the required deliverable is *mapped_rows* and the starting_stock includes `account_index`, `period_expanded`, and `store_expanded`, the necessary steps are:  
1. **Load the account dictionary** (`load_dictionary`) to attach mapping definitions.  
2. **Expand the account group** (`expand_account`) to expose `source_rows`.  
3. **Map lines** (`map_lines`) to assign reporting lines to `source_rows`, producing `mapped_rows`.  
4. **Publish** immediately if `mapped_rows` satisfies the deliverable.  

**Applicability**:  
This sequence works when:  
- `source_rows` are not already available in starting_stock.  
- No aggregation (`store_totals`) is required for the deliverable.  
- The account dictionary is explicitly needed for mapping.  

**Observations from R05**:  
- `load_dictionary` and `expand_account` unlocked `source_rows`, enabling `map_lines`.  
- Publication succeeded after 4 calls, meeting the minimum required steps.  

**Untested Possibilities**:  
- If `source_rows` are already present in starting_stock, skipping `expand_account` might reduce calls.  
- If `aggregate` is required later, this sequence would need reordering.  

**Evidence-Ruled-Out Cases**:  
- No need to call `expand_period` or `aggregate` when the deliverable is solely `mapped_rows`.  
- Reusing `account_index` from starting_stock avoids redundant indexing.  

**Alternative Explanations**:  
Other trajectories might require `index_accounts` if `account_index` is missing, or `load_dictionary` might be optional if mappings are implicit. This rule applies only to cases where the starting_stock and deliverable match R05's conditions.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Index, Load, Map, Publish**

**Supported Rules:**  
- To deliver `mapped_rows`, **index_accounts** (to link source accounts to supplier keys), **load_dictionary** (to attach the account dictionary), and **map_lines** (to assign reporting lines) must be executed in sequence.  
- **Publish** completes the order once `mapped_rows` is available.  

**Applicability:**  
- This sequence was successful in trajectory **R06** (observed steps: `index_accounts` → `load_dictionary` → `map_lines` → `publish`).  
- The required output `mapped_rows` was achieved without unnecessary steps (e.g., no aggregation or expansions were needed here).  

**Unresolved Cases:**  
- **Untested possibilities:** Could `load_dictionary` precede `index_accounts`? Could `map_lines` skip `load_dictionary` if the dictionary is already attached?  
- **Ruled out by evidence:** No need to expand groups (`expand_account`, `expand_period`, `expand_store`) or aggregate (`aggregate`) in this case, as the required output was achieved directly via mapping.  

**Note:** A single trajectory cannot confirm universal rules. Alternative paths (e.g., reordering steps or skipping `load_dictionary` if redundant) remain plausible but untested here.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expand Account Group to Unlock Source Rows for Publication

**Supported Rules**  
- **Expand `account` group** is required to make `source_rows` available when the deliverable targets original postings with source account data.  
- **Publication succeeds** when `source_rows` are present in `available_outputs` alongside required metadata (period, store, etc.).  

**Applicability**  
- This applies to work orders where the deliverable explicitly requires `source_rows` (e.g., "Deliver one original posting per row...").  
- Trajectory **R08** confirms that `expand_account` unlocks `source_rows` (observed in step 3: `available_outputs` includes `source_rows` post-expansion).  

**Unresolved Cases**  
- **Untested possibility**: Could `source_rows` be accessed without expanding `account` in other configurations? (No evidence here; this trajectory only tested expanding `account`.)  
- **Evidence rules out**: Expanding `period` or `store` alone is insufficient to unlock `source_rows` (observed in steps 1–2: `source_rows` remain missing until `account` is expanded).  

**Alternative Explanations**  
- The `account_index` and `dictionary_attached` (starting_stock) might indirectly enable `source_rows`, but the trajectory explicitly links their availability to `expand_account`.  
- Other expansions (e.g., `period`, `store`) may support ancillary data but are not prerequisites for publication in this case.  

**Cited Observations**  
- Trajectory R08, step 3: `available_outputs` gains `source_rows` after `expand_account`.  
- Terminal success confirms `source_rows` were sufficient for publication.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Account Mapping Workflow**

**Supported Rule**:  
When the deliverable requires assigning reporting lines to source accounts (`mapped_rows`), the sequence **`expand_account` → `load_dictionary` → `map_lines`** is necessary to prepare and apply the mapping. This is supported by trajectory **R10**, where these steps generated the required output and enabled successful publication.

**Applicability**:  
- **Prerequisites**: The worksheet must already contain `account_index` (from starting_stock) and `period_expanded` (as in R10).  
- **Dependencies**: `expand_account` unlocks `source_rows`, which are required for `map_lines`. `load_dictionary` provides the reference data for mapping.  

**Unresolved Cases**:  
- Whether `expand_store` or `load_dictionary` can be reordered (e.g., loading the dictionary before expanding accounts) is untested here.  
- The necessity of `expand_period` or `aggregate` in similar workflows remains unproven, as they were unused in this case.  

**Observations from R10**:  
- `expand_account` and `load_dictionary` enabled `map_lines` to produce `mapped_rows`, fulfilling the deliverable.  
- The evidence rules out the need for `aggregate` or `expand_period` in this specific task.  

**Alternative Explanations**:  
- If `source_rows` were already available without `expand_account`, the mapping step might bypass account expansion. However, this case confirms the current workflow.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Work Order Processing

**Supported Rules and Observations:**
- **Expanding the account group** (`expand_account`) generates the required `source_rows` output, which is essential for the deliverable of original postings with period, store, source account, and signed amount. This was confirmed in trajectory **R20** after step 3, where `source_rows` became available.
- **Publication requires the deliverable to be fully met**. In **R20**, publication failed despite `source_rows` being present, suggesting that additional prerequisites (e.g., data integrity or completeness) may not have been met. However, the failure occurred after unnecessary steps (`map_lines`, `aggregate`) were applied, which may have altered or obscured the required output.

**Applicability:**
- To fulfill the deliverable, prioritize **`expand_account`** after loading the dictionary and expanding the store group. Avoid applying `map_lines` or `aggregate` unless explicitly required by the deliverable, as they may overwrite or replace critical outputs like `source_rows`.

**Unresolved Cases:**
- **Untested possibility**: Whether publication could succeed if triggered **immediately after step 3** (when `source_rows` was available) without subsequent processing. The evidence does not confirm this, as the trajectory proceeded to apply additional steps.
- **Evidence rules out**: The necessity of `map_lines` or `aggregate` for the deliverable, as their application in **R20** did not improve the outcome and may have contributed to the failed publication.

**Alternative Explanations:**
- The failed publication might have resulted from missing prerequisites unrelated to the steps taken (e.g., incomplete data linkage or validation checks). However, the trajectory does not clarify this.
</trajectory_skill>