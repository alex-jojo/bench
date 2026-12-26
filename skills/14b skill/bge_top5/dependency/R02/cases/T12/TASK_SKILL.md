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

<trajectory_skill id="R08">


### Provisional Skill: Expansion Order for Source Rows

**Rule:**  
When the target deliverable requires `source_rows` (original postings with period, store, source account, and signed amount), expanding groups in the sequence **`expand_period` → `expand_store` → `expand_account`** is a valid approach to unlock the required data. This sequence was successful in trajectory **R08**, where `source_rows` became available after all three expansions and enabled publication.

**Applicability:**  
This pattern applies when the worksheet requires exposing nested groups (period, store, account) to reveal `source_rows`. The expansions must be performed in order, as each subsequent expansion depends on the prior one being completed (e.g., `expand_account` likely resolves final mappings to produce `source_rows`).

**Unresolved Cases:**  
- **Untested Possibility:** Could a different expansion order (e.g., `expand_account` first) also yield `source_rows`? The evidence does not rule this out, as the trajectory only demonstrates one valid path.  
- **Alternative Explanation:** The `source_rows` might have been indirectly dependent on the `account_index` or `dictionary_attached` (already present in starting_stock), but the observed steps explicitly required the three expansions.  

**Evidence from R08:**  
- After `expand_period`, `expand_store`, and `expand_account`, `source_rows` appeared in available_outputs.  
- Publication succeeded only after all three expansions, confirming their necessity for the deliverable.  

**Note:** A single example cannot establish an "always" rule. Other trajectories may require different sequences or additional steps (e.g., `map_lines` or `aggregate`).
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

<trajectory_skill id="R17">


### Provisional Skill: Mapping Precedence for Reporting-Line Assignment

**Supported Rule**:  
To deliver `mapped_rows` (reporting-line detail), **index accounts** first (`index_accounts`) to create an account index, then **map lines** (`map_lines`) to assign reporting lines. Aggregation (`aggregate`) is unnecessary unless `store_totals` is explicitly required.

**Applicability**:  
- Observed in trajectory **R17**:  
  - `index_accounts` was correctly applied first (Step 2), producing `account_index`.  
  - However, `map_lines` (required to generate `mapped_rows`) was **never executed**.  
  - Instead, `aggregate` was called (Step 4), which failed because:  
    - `aggregate` requires `mapped_rows` as input (via `map_lines`), but this prerequisite was unmet.  
    - The operation voided the candidate, ending the order prematurely.  

**Untested Possibility**:  
- Whether `load_dictionary` or `expand_*` operations (e.g., `expand_store`) were needed to prepare data for `map_lines`. These were not tested in R17.  

**Evidence-Ruled-Out Cases**:  
- Using `aggregate` before `map_lines` is invalid for this task. The attempt in R17 confirmed this: applying `aggregate` without `mapped_rows` voided the candidate.  

**Alternative Explanations**:  
- The trajectory might have prioritized aggregation mistakenly, assuming `mapped_rows` was already present. However, the starting_stock explicitly listed `source_rows`, not `mapped_rows`, confirming the need for `map_lines`.  

**Actionable Insight**:  
Always verify that `map_lines` is executed **before** any aggregation steps when `mapped_rows` is the target deliverable.
</trajectory_skill>