<trajectory_skill id="R02">


### Provisional Skill: Store Group Expansion for Store Key Materialization

**Established Observations (R02):**  
- Expanding the store group (`expand_store`) directly produces the required `store_expanded` output, fulfilling the "Store handoff" work order target.  
- The trajectory confirms that `store_expanded` is sufficient for publication, even when other group expansions (e.g., `expand_period`) are performed first.  

**Untested Possibilities:**  
- Whether `expand_account` or `index_accounts` is ever required for store key materialization (not invoked in this case).  
- Whether alternative sequences (e.g., skipping `expand_period`) could also achieve the deliverable.  

**Ruled-Out Cases:**  
- The need for `map_lines` or `aggregate` in this specific task, as their outputs (`mapped_rows`, `store_totals`) were not required for publication.  

**Limitations:**  
This single trajectory cannot establish that `expand_store` is *always* sufficient for `store_expanded`. Alternative contexts (e.g., nested groups, missing dictionaries) might necessitate additional steps.  

**Preserved Explanations:**  
- The success of `expand_store` may depend on the worksheet’s initial state (e.g., `dictionary_attached` already present).  
- The `expand_period` step may have been redundant here but could be meaningful in workflows requiring temporal grouping.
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

<trajectory_skill id="R06">


### Provisional Skill: *Mapping Lines for Reporting-Line Detail*

**Observed Conditions (R06):**  
- The required output `mapped_rows` was achieved by applying `map_lines` after prerequisites `dictionary_attached` (from `load_dictionary`) and `account_index` (from `index_accounts`) were completed.  
- The trajectory confirms that these three steps (load dictionary → index accounts → map lines) are **sufficient** to meet the deliverable "Reporting-line detail" when starting stock includes `source_rows` and expanded groups (`account_expanded`, etc.).  

**Evidence Rules Out:**  
- **Redundant processing**: Reapplying `load_dictionary`, `index_accounts`, or `map_lines` after their outputs exist would void the candidate (as per "single-use processing" rules).  
- **Unnecessary aggregation**: The `aggregate` tool was not required here, as the deliverable did not demand `store_totals`.  

**Untested Possibilities:**  
- Whether `map_lines` is **always** required if `mapped_rows` is missing (e.g., if `source_rows` were already mapped in starting stock).  
- Whether alternative orders (e.g., `index_accounts` before `load_dictionary`) could achieve the same result (though this trajectory’s success suggests dependency on `dictionary_attached` first).  

**Applicability:**  
This skill applies to work orders targeting `mapped_rows` with missing prerequisites. It assumes starting stock includes `source_rows` and expanded groups.  

**Unresolved Cases:**  
- Scenarios where `mapped_rows` is already present in starting stock (no need for `map_lines`).  
- Cases requiring `aggregate` for deliverables involving `store_totals`.  

**Cited Trajectory:** R06 (steps 1–4).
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