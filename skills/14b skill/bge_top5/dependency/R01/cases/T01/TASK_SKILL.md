<trajectory_skill id="R03">


### Provisional Skill: **Expand Account Group for Materializing Source Accounts**

**Supported Rule**:  
If the required output is `account_expanded` (as in this task), the critical step is to apply the `expand_account` tool. This action directly produces the needed output (`account_expanded`) and satisfies the work order's target of materializing original source account codes. The trajectory confirms this: after `expand_account` was executed, `account_expanded` appeared in `available_outputs`, enabling successful publication.

**Applicability**:  
This rule applies when the deliverable explicitly requires `account_expanded` and no prior processing has already generated it. The trajectory shows that expanding the account group is both necessary and sufficient for this goal, as other expansions (e.g., `expand_period`, `expand_store`) were not required to complete the task.

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` be skipped if other operations (e.g., `map_lines` or `index_accounts`) indirectly generate `account_expanded`? The evidence does not rule this out but also does not confirm it.  
- **Alternative Order**: The trajectory expanded `period` and `store` first, but the public instructions allow reordering independent operations. It is unclear whether `expand_account` could have been the first step.  

**Evidence Summary**:  
- **Confirmed**: `expand_account` → `account_expanded` (Trajectory R03, Step 3).  
- **Ruled Out**: No need for `map_lines` or `index_accounts` in this case, as the deliverable did not require `mapped_rows` or `account_index`.  

**Note**: A single trajectory cannot establish universal rules (e.g., "always expand account first"), but this case strongly supports `expand_account` as the key action for `account_expanded`-based deliverables.
</trajectory_skill>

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

<trajectory_skill id="R09">


### Provisional Skill: Account Expansion Precedent for Indexing

**Supported Rule**:  
To generate the `account_index` output, the `expand_account` operation must first be executed to produce `account_expanded`. This is evidenced by the trajectory **R09**, where `expand_account` (Step 2) was required before `index_accounts` (Step 3) could successfully produce `account_index`. The observation confirms that `account_expanded` was a prerequisite for `index_accounts`.

**Applicability**:  
This rule applies when the target deliverable explicitly requires `account_index` and the worksheet lacks `account_expanded` in the starting stock. The trajectory demonstrates that failing to expand the account group first would prevent indexing (as `index_accounts` would lack its prerequisite).

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_period` or `expand_store` be performed first without affecting the validity of `index_accounts`? The evidence does not rule this out, as the trajectory does not test alternative expansion orders.  
- **Evidence-Ruled-Out Case**: The trajectory confirms that `index_accounts` cannot be applied without `account_expanded` (as seen in Step 3, where `account_expanded` was already available).  

**Alternative Explanations**:  
While the trajectory supports the necessity of `expand_account` for `index_accounts`, other workflows might exist if the supplier’s batch already includes `account_expanded` (not tested here). This skill is provisional and context-dependent on the starting stock configuration.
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