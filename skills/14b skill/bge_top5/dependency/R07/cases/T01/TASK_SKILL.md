<trajectory_skill id="R04">


### Provisional Skill: Direct Indexing for Account Handoff

**Supported Rule**:  
When the deliverable requires an `account_index` and the worksheet already includes `dictionary_attached` in starting_stock, applying `index_accounts` directly produces the required output without needing prior expansions (e.g., `expand_account`, `expand_store`). This avoids unnecessary steps like mapping or aggregation.

**Applicability**:  
- **Established by**: Trajectory R04 (steps 2–4). The `index_accounts` tool generated `account_index` immediately, bypassing expansions and mapping. Publication succeeded after this single processing step.  
- **Prerequisites**: `dictionary_attached` must be preloaded (as in starting_stock), and no group expansions are required for the account index operation.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**: Expansions (`expand_account`, etc.) or mapping (`map_lines`) are unnecessary here. The evidence shows they were omitted without failure.  
- **Untested**: Whether `index_accounts` would require additional prerequisites (e.g., `source_rows`) if `dictionary_attached` were missing or incomplete.  

**Limitations**:  
- This rule applies only to work orders where `dictionary_attached` is already present and the deliverable is strictly `account_index`. Other cases (e.g., needing grouped totals or nested expansions) may require different sequences.  
- A single example cannot confirm this is universally applicable; alternative workflows (e.g., involving expansions) remain plausible in other contexts.  

**Cited Evidence**:  
- Trajectory R04: `index_accounts` produced `account_index` directly, followed by successful publication (step 4). No expansions or mappings were needed.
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

<trajectory_skill id="R12">


### Provisional Skill: **Account Index Prerequisite**

**Supported Rule:**  
To generate the `account_index` output, the **account dictionary must be attached** (`dictionary_attached`) **before** invoking `index_accounts`. This is evidenced by the failure in trajectory **R12**, where `index_accounts` was called without first using `load_dictionary`, leading to irreversible voiding of the candidate.

**Applicability:**  
- **Required Prerequisite:** `load_dictionary` must precede `index_accounts`.  
- **Context:** The work order targets `account_index`, which depends on the account dictionary for mapping source accounts to supplier keys.  
- **Observations:** In R12, `dictionary_attached` was missing when `index_accounts` was executed, causing failure.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** `index_accounts` can be applied without `dictionary_attached` (e.g., R12 confirms this leads to voiding).  
- **Untested:** Whether `expand_period` or other expansions are required for `index_accounts` (initial stock already included `period_expanded`, so no evidence of necessity).  

**Alternative Explanations:**  
- The failure in R12 might also involve missing `source_rows` or `account_expanded`, but these were present in the available outputs (step 3). The critical missing link was `dictionary_attached`.  

**Trajectory Reference:**  
- **R12** (steps 1–4): `load_dictionary` was not called before `index_accounts`, causing voiding.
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