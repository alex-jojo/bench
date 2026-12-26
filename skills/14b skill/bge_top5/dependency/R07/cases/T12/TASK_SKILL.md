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

<trajectory_skill id="R08">


### Provisional Skill: Expanding Key Groups to Unlock Source Rows

**Supported Rule**:  
Expanding the `period`, `account`, and `store` groups in sequence (as in trajectory **R08**) generates the required `source_rows` output, enabling successful publication. This sequence fulfilled the deliverable by making the target data available.

**Applicability**:  
- **Observations**: In **R08**, expanding these three groups (with `expand_period` → `expand_account` → `expand_store`) directly led to the appearance of `source_rows` in the worksheet. Publication succeeded immediately afterward, confirming the deliverable was met.  
- **Resource Constraints**: The trajectory used 4 calls (minimum possible) and 4 work units, aligning with the efficiency rules.  

**Unresolved Cases**:  
- **Untested Possibilities**:  
  - Could a different order of expansions (e.g., `expand_store` first) achieve the same result?  
  - Is it possible to skip one expansion (e.g., `expand_account`) if the `account_index` and `dictionary_attached` already provide sufficient context?  
- **Evidence-Ruled-Out Cases**:  
  - The trajectory confirms that **without** expanding these groups, `source_rows` remains missing. Thus, skipping any of these expansions would fail to meet the deliverable.  

**Alternative Explanations**:  
- The `source_rows` might depend on interdependent expansions (e.g., `expand_period` must precede `expand_account` due to data dependencies).  
- The `account_index` and `dictionary_attached` might implicitly resolve some account-level data, but the trajectory still required explicit `expand_account` to unlock `source_rows`.  

**Caveat**:  
This rule is provisional and derived from a single successful instance. Further testing is needed to confirm if this sequence is universally required or if alternative paths exist.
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

<trajectory_skill id="R16">


### Provisional Skill: Index Accounts Before Mapping Lines

**Supported Rule:**  
To successfully execute `map_lines`, the `index_accounts` operation must be completed first. This is required to establish the batch index linking source accounts to supplier records, which is a prerequisite for assigning reporting lines to postings.

**Applicability:**  
- **Established by Observations (Trajectory R16):**  
  - The `map_lines` action failed (causing `candidate_void`) despite `source_rows` being available after `expand_store`. This indicates that `map_lines` depends on prerequisites beyond just `source_rows`.  
  - The `index_accounts` output was missing in the available outputs at the time of the failed `map_lines` attempt, suggesting it was never executed.  

- **Evidence Rules Out:**  
  - Directly applying `map_lines` without first completing `index_accounts` is invalid. The failure in R16 confirms this dependency.  

- **Untested Possibilities:**  
  - Whether `expand_account` or `load_dictionary` alone could resolve the missing prerequisite for `map_lines` (though `dictionary_attached` was present, the missing `account_index` remains unresolved).  
  - If `index_accounts` could be skipped if `account_expanded` (from starting_stock) already provides sufficient linkage (this is untested and speculative).  

**Unresolved Cases:**  
- The exact relationship between `account_expanded` (from starting_stock) and `index_accounts` is unclear. It is unknown whether `account_expanded` alone satisfies the prerequisite for `map_lines` or if `index_accounts` is strictly required.  
- No evidence confirms whether `index_accounts` is redundant if `account_expanded` is already present.  

**Actionable Insight:**  
Always prioritize `index_accounts` before `map_lines` to avoid voiding the candidate. Reuse `account_expanded` (from starting_stock) if it satisfies the index linkage, but explicitly verify this dependency if `index_accounts` is not already completed.
</trajectory_skill>