<trajectory_skill id="R03">


### Provisional Skill: Store Expansion for Deliverable Completion

**Supported Rule:**  
To fulfill a deliverable requiring `store_expanded`, the `expand_store` operation must be applied. Observations from trajectory **R03** confirm that after calling `expand_store`, the required output `store_expanded` appeared in `available_outputs`, enabling successful publication. This establishes that `expand_store` is a necessary prerequisite for materializing the store key on the worksheet.

**Applicability:**  
This rule applies when the target deliverable explicitly requires `store_expanded` (as in this case). The trajectory demonstrates that no other operations (e.g., `expand_period`, `expand_account`) were strictly required to achieve the deliverable, though they were executed in this instance. Independent operations may be reordered or omitted unless their outputs are explicitly needed for the deliverable.

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_store` alone suffice without prior expansions? The trajectory does not test this, as `expand_period` and `expand_account` were also called. However, the evidence does not rule out the possibility that those steps were unnecessary for this specific deliverable.  
- **Alternative Explanations:** The `expand_period` and `expand_account` steps might have been part of a broader workflow or standard practice, but their absence could be tolerated if the deliverable only depends on `store_expanded`.  

**Evidence-Ruled-Out Cases:**  
- The trajectory confirms that `store_expanded` cannot be achieved without first applying `expand_store`. Attempts to publish before this step would fail, as `store_expanded` is not present in the initial `available_outputs`.  

**Preserved Alternatives:**  
Other operations (e.g., `map_lines`, `aggregate`) may become necessary if the deliverable requires additional processing beyond `store_expanded`. This case does not address those scenarios.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Index-Accounts → Expand-Store → Map-Lines → Publish

**Supported Rule**:  
When the required output is `mapped_rows` and the worksheet lacks `source_rows`, use **`index_accounts`** to prepare account mappings, then **`expand_store`** to expose `source_rows`, followed by **`map_lines`** to assign reporting lines. Publish immediately after generating `mapped_rows` if no further processing is required.

**Applicability**:  
- Confirmed by trajectory **R05**, where `source_rows` were missing initially and required `expand_store` to unlock them before `map_lines` could produce `mapped_rows`.  
- The sequence reused existing outputs (`account_expanded`, `dictionary_attached`) and avoided redundant operations (e.g., no need to re-index accounts after `index_accounts` was already applied).

**Unresolved Cases**:  
- **Untested**: Whether `source_rows` could be obtained via alternative methods (e.g., `expand_account` or `expand_period`) instead of `expand_store`.  
- **Evidence Rules Out**: Using `aggregate` or `load_dictionary` as prerequisites for `map_lines` in this context, as they were unused and irrelevant to the `mapped_rows` deliverable.  

**Alternative Explanations**:  
- If `source_rows` were already present in the worksheet, `expand_store` and `index_accounts` might be skipped.  
- The order of operations (e.g., `expand_store` before `map_lines`) could vary if dependencies differed, but this case required strict sequencing due to single-use processing.  

**Cited Observations**:  
- Trajectory **R05** steps: `index_accounts` → `expand_store` (unlocked `source_rows`) → `map_lines` (produced `mapped_rows`) → `publish`.  
- Terminal success confirmed `mapped_rows` met the deliverable with 4 optimal calls.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Index Accounts → Map Lines → Aggregate → Publish**

**Supported Rules & Observations**  
- **Dependency Chain**: The trajectory establishes that `index_accounts` (to create `account_index`) must precede `map_lines` (to generate `mapped_rows`), which in turn is required for `aggregate` (to produce `store_totals`). This sequence was necessary to meet the deliverable of `store_totals` (observed in *R07* steps 1–4).  
- **Prerequisite Validation**: Initial outputs (`account_expanded`, `period_expanded`, `store_expanded`, `source_rows`, `dictionary_attached`) were already present, bypassing the need for expansion tools. However, if expansions were missing, `expand_account`, `expand_period`, or `expand_store` would likely be required first (untested in this case).  
- **Publication Trigger**: `publish` was called only after all required outputs (`store_totals`) were completed, aligning with the rule to "publish when the worksheet meets the requested deliverable."

**Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled Out**: Skipping `index_accounts` or `map_lines` is invalid, as their outputs (`account_index`, `mapped_rows`) are prerequisites for `aggregate` (confirmed by *R07*’s irreversible failure if these steps were omitted).  
- **Untested**: Whether `load_dictionary` could be omitted if `dictionary_attached` were absent (this case assumed it was already present). Other trajectories might require it.  

**Applicability & Limitations**  
This sequence applies when:  
- Starting stock includes `source_rows` and expansions (`account_expanded`, etc.).  
- The deliverable is `store_totals` (or similar aggregation).  

**Unresolved Cases**  
- No evidence confirms whether alternative paths (e.g., reordering `index_accounts` and `map_lines`) would work.  
- No data on handling missing expansions (e.g., if `account_expanded` were absent initially).  

**Trajectory Reference**  
- *R07* (terminal task success): Steps 1–4 validated the dependency chain.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Account and Store Expansion Preceding Mapping**

**Supported Rule:**  
To generate `mapped_rows` (the required deliverable), the sequence **expand_account → index_accounts → expand_store → map_lines** is necessary. This ensures prerequisites for mapping (account indexing and store expansion) are met before assigning reporting lines.

**Applicability:**  
- **Observations from R10:**  
  - `expand_account` and `expand_store` unlocked `source_rows` and `store_expanded`, which were prerequisites for `map_lines`.  
  - `index_accounts` created `account_index`, a dependency for mapping.  
  - Publication succeeded only after `mapped_rows` was produced.  

- **Resource Constraints:**  
  - Starting stock included `period_expanded` and `dictionary_attached`, avoiding redundant steps.  
  - Work units decreased predictably with each irreversible processing step.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `expand_store` could precede `expand_account` (order independence not validated here).  
- **Ruled Out:** Skipping `expand_account` or `index_accounts` (both were required to generate `mapped_rows`).  

**Unresolved Cases:**  
- Variability in starting_stock (e.g., missing `period_expanded`) might require additional expansions.  
- Alternative paths (e.g., using `aggregate` first) were not tested in this trajectory.  

**Trajectory Reference:**  
- **R10** confirmed the necessity of the expansion → indexing → mapping sequence.  
- **Key Observation:** `map_lines` failed if `account_index` or `source_rows` were missing (implied by the step-by-step success).  

**Preserved Alternatives:**  
- If `account_index` is preloaded, `index_accounts` might be skipped.  
- Other group expansions (e.g., `expand_period`) may be optional depending on deliverables.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Prerequisite Validation for Expansion Operations

**Supported Rule:**  
Expanding a store group (`expand_store`) requires prerequisite data (e.g., `source_rows`) to be present on the worksheet. Attempting `expand_store` without these prerequisites voids the candidate and ends the order.

**Applicability:**  
- **Established by Observations (Trajectory R13):**  
  - After `expand_period` (which produced `period_expanded`), the agent attempted `expand_store` but triggered a `candidate_void`.  
  - The `available_outputs` at that step included only `base_worksheet`, `dictionary_attached`, and `period_expanded`—no `source_rows` or `mapped_rows`, which are typically prerequisites for store expansion.  
  - This confirms that `expand_store` cannot proceed without prior data preparation (e.g., mapping lines or indexing accounts).  

- **Untested Possibilities:**  
  - Whether `expand_account` or `index_accounts` (which might generate `account_index` or `account_expanded`) could indirectly enable `expand_store` by fulfilling hidden dependencies.  
  - Whether `map_lines` (producing `mapped_rows`) could be a direct prerequisite for `expand_store`.  

- **Evidence-Ruled-Out Cases:**  
  - The assumption that `expand_period` alone suffices to enable `expand_store` is invalid.  
  - The assumption that `expand_store` can proceed without `source_rows` or `mapped_rows` is invalid.  

**Unresolved Cases:**  
- The exact dependency graph between `expand_account`, `index_accounts`, `map_lines`, and `expand_store` remains untested.  
- Whether `dictionary_attached` or `base_worksheet` alone could satisfy prerequisites for `expand_store` is unknown.  

**Actionable Insight:**  
Prioritize verifying prerequisites (e.g., `source_rows`, `mapped_rows`) before attempting `expand_store`. If missing, consider interleaving `map_lines` or `index_accounts` to generate required outputs.
</trajectory_skill>