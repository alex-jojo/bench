<trajectory_skill id="R04">


### Provisional Skill: Direct Indexing for Account Handoff

**Supported Rule:**  
When the required output is `account_index` and the starting_stock includes `base_worksheet` and `dictionary_attached`, applying `index_accounts` directly completes the task without needing prior expansions (e.g., `expand_account`, `expand_store`, or `map_lines`).  

**Applicability:**  
- Confirmed by trajectory **R04**, where `index_accounts` succeeded immediately after inspection, producing the required `account_index` and enabling publication.  
- No prerequisites (e.g., expanded groups or mapped rows) were required in this case, as the `base_worksheet` and `dictionary_attached` provided sufficient context for indexing.  

**Unresolved Cases:**  
- **Untested Possibility:** Whether prior expansions (e.g., `expand_account`) might be required if the `base_worksheet` lacks explicit account groupings.  
- **Evidence-Ruled-Out Case:** The need for `map_lines` or `aggregate` in this specific task, as they were unused and the deliverable was achieved without them.  

**Alternative Explanations Preserved:**  
- The `base_worksheet` may already contain pre-grouped account data, bypassing the need for expansions.  
- The `dictionary_attached` could implicitly resolve account mappings, avoiding separate indexing steps.  

**Trajectory Reference:**  
- **R04** (steps 2–4): `index_accounts` alone completed the required output, validated by publication success.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: `Map Lines with Index and Expansion`

**Supported Rule**:  
When the required output is `mapped_rows` and the starting_stock includes `dictionary_attached`, `period_expanded`, and `store_expanded`, the sequence **`index_accounts` → `expand_account` → `map_lines` → `publish`** reliably fulfills the deliverable. This applies to work orders targeting reporting-line assignment with pre-attached dictionaries and expanded periods/stores.

**Applicability**:  
- **Established by**: Trajectory R05 (observed steps 1–4).  
- **Prerequisites**:  
  - `dictionary_attached` (already in starting_stock).  
  - `period_expanded` and `store_expanded` (already in starting_stock).  
  - No prior `account_expanded` or `source_rows` (required for `map_lines`).  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**:  
  - No need for `load_dictionary` (dictionary already attached).  
  - No need for `aggregate` (target is `mapped_rows`, not `store_totals`).  
- **Untested**:  
  - Whether `expand_account` is strictly necessary if `source_rows` are already available.  
  - Whether `index_accounts` could be skipped if account mappings are pre-indexed.  

**Alternative Explanations**:  
- If `source_rows` were missing, `expand_account` might be redundant.  
- If `dictionary_attached` were absent, `load_dictionary` would likely precede `index_accounts`.  

**Note**: This rule is provisional and derived from a single trajectory. It assumes starting_stock conditions and does not generalize to cases requiring `aggregate` or `load_dictionary`.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Store Close Schedule Delivery

**Supported Rule:**  
To deliver `store_totals` for periods, stores, and reporting lines, **index accounts**, **map lines**, and **aggregate** must be executed in sequence, followed by **publish**. This trajectory confirms that these three processing steps (indexing, mapping, aggregation) are necessary and sufficient when the worksheet already contains expanded groups (`account_expanded`, `period_expanded`, `store_expanded`) and the `dictionary_attached` is present.

**Applicability:**  
- **Required Prerequisites:**  
  - `account_expanded`, `period_expanded`, `store_expanded`, and `dictionary_attached` must be available (as in this trajectory).  
  - `source_rows` must exist to enable `map_lines`.  
- **Ordering:** The sequence `index_accounts → map_lines → aggregate` is valid here, though reordering may be permissible if dependencies are met (e.g., `map_lines` requires `source_rows`, which is already present).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_account`, `expand_period`, or `expand_store` be reapplied if their outputs were missing? (Not ruled out by this trajectory.)  
- **Alternative Explanations:** If `source_rows` were missing, `map_lines` would fail. This trajectory assumes `source_rows` is already present.  

**Evidence from Trajectory R07:**  
- The steps `index_accounts`, `map_lines`, and `aggregate` were required to produce `account_index`, `mapped_rows`, and `store_totals`, which satisfied the deliverable.  
- Publication succeeded only after all three processing steps completed.  
- No expansion tools were needed because their outputs were already in `starting_stock`.  

**Limitation:**  
A single trajectory cannot confirm that this sequence is universally required. Other configurations (e.g., missing expansions, different output names) might necessitate additional steps.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: Dictionary Attachment Workflow

**Supported Rule:**  
When the required output is `dictionary_attached`, the correct action is to invoke the `load_dictionary` tool. This directly produces the necessary output without requiring prior expansions unless `account_expanded` is explicitly missing from available outputs.

**Applicability:**  
- **Trajectory R09** confirms that `load_dictionary` successfully achieves `dictionary_attached` when called after inspecting the worksheet.  
- The `expand_account` step in R09 was likely a preparatory action to generate `account_expanded` (initially missing), but the tool description for `load_dictionary` does not explicitly require this. Thus, `expand_account` may be an unnecessary step in this case.

**Unresolved Cases:**  
- Whether `expand_account` is a prerequisite for `load_dictionary` remains untested. The evidence does not rule out the possibility that `load_dictionary` could succeed without `account_expanded`, but the trajectory shows it was done in this instance.  
- Alternative explanations exist: `expand_account` might have been performed to fulfill a hidden dependency not documented in the tool descriptions.  

**Observations:**  
- `load_dictionary` is sufficient for the target `dictionary_attached` (R09, step 3).  
- `expand_account` does not appear to be strictly required for `load_dictionary` success, though it was used here.  

**Conclusion:** Prioritize `load_dictionary` when the deliverable is `dictionary_attached`. Re-evaluate `expand_account` necessity in future cases unless explicitly required by missing outputs.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Reporting Line Assignment Workflow

**Supported Rules:**
- To deliver `mapped_rows`, **expand_store** must be executed first to unlock store group data, followed by **index_accounts** to link accounts to supplier records.  
- **expand_account** is required to expose `source_rows`, a prerequisite for **map_lines** (which generates `mapped_rows`).  
- **publish** succeeds only after `mapped_rows` is available and all prior steps are completed without voiding the candidate.  

**Applicability:**  
This sequence applies when the work order requires `mapped_rows` and the starting_stock includes `dictionary_attached` and `period_expanded` (as in trajectory R10). The order of expansions (store → account) and indexing is critical to unlock dependencies for mapping.  

**Unresolved Cases:**  
- Alternative paths (e.g., reordering expansions or using `expand_period` first) are not tested here.  
- The role of `period_expanded` in this workflow remains unexplored, as it was not used in the successful trajectory.  

**Evidence from R10:**  
- `expand_store` → `index_accounts` → `expand_account` → `map_lines` → `publish` completed the task in 5 optimal calls.  
- Missing `source_rows` before `expand_account` was resolved by expanding the account group.  
- Publication failed if any step was omitted or reordered (e.g., mapping without `source_rows` would void the candidate).  

**Alternative Explanations:**  
- If `source_rows` were already present in starting_stock, `expand_account` might be skipped.  
- `load_dictionary` (producing `dictionary_attached`) may be redundant if the supplier batch already includes account mappings.
</trajectory_skill>