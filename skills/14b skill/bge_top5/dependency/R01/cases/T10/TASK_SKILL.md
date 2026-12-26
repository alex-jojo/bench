<trajectory_skill id="R02">


### Provisional Skill: Store Expansion for Handoff Deliverables

**Supported Rule**:  
When the required output is `store_expanded` (as in the "Store handoff" work order), **expanding the store group** (`expand_store`) is sufficient to materialize the store key on records. This action directly produces the required output without needing prior expansion of other groups like `period`.

**Applicability**:  
- Confirmed by trajectory **R02**, where `expand_store` (step 3) generated the required `store_expanded` output, enabling successful publication (step 4).  
- The earlier `expand_period` (step 2) was unnecessary for this task, as the work order’s target did not depend on period-specific groupings.  

**Unresolved Cases**:  
- **Untested possibility**: Could `expand_period` ever be required for `store_expanded`? The evidence here rules it out, but dependencies might vary across work orders.  
- **Alternative explanation**: The agent might have assumed a hidden dependency (e.g., period expansion as a prerequisite for store expansion). However, the tool descriptions and task instructions do not specify such a dependency.  

**Key Observations**:  
- Trajectory R02 used 4 calls but could have succeeded in 3 by skipping `expand_period`.  
- The `store_expanded` output is directly produced by `expand_store`, with no mention of prerequisites in the tool’s description.  

**Preserved Alternatives**:  
- Other work orders might require `expand_period` for unrelated deliverables (e.g., time-based aggregations).  
- The `expand_account` or `index_accounts` tools might be relevant for tasks involving account mappings, but not here.  

This skill emphasizes direct action on the required output group (`store`) and avoids speculative expansions of unrelated groups.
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

<trajectory_skill id="R07">


### Provisional Skill: **Dictionary-Driven Mapping to Aggregation**

**Supported Rules**  
- **Sequence Dependency**: To produce `store_totals`, first load the account dictionary (`load_dictionary`), then map source rows to reporting lines (`map_lines`), and finally aggregate by grouping keys (`aggregate`). This sequence ensures prerequisites (e.g., dictionary attachment, mapped rows) are met before aggregation.  
- **Prerequisite Validation**: The trajectory confirms that `map_lines` requires `dictionary_attached` (loaded via `load_dictionary`), and `aggregate` depends on `mapped_rows`. Skipping these steps voids the candidate.  

**Applicability**  
- **When**: The deliverable requires `store_totals` and the starting stock lacks `dictionary_attached` or `mapped_rows`.  
- **Observations**: In trajectory **R07**, the successful path used `load_dictionary` → `map_lines` → `aggregate` → `publish` with no redundant steps.  

**Unresolved Cases**  
- **Untested Alternatives**: Could `index_accounts` replace `load_dictionary` if the supplier’s batch already links accounts to keys? (Not tested here; `index_accounts` was unused in R07.)  
- **Conditional Dependencies**: If starting stock included `mapped_rows` or `dictionary_attached`, the sequence might be shortened.  

**Evidence-Ruled-Out Possibilities**  
- **Skipping `load_dictionary`**: The trajectory shows that without `dictionary_attached`, `map_lines` fails (as seen in the initial missing outputs).  

**Note**: A single trajectory (e.g., R07) does not confirm universal rules. For example, if `expand_store` or `expand_period` were required, they would appear in the starting stock or steps. Here, they were pre-provided, so unused.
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