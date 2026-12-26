<trajectory_skill id="R04">


### Provisional Skill: Index Accounts for Account Index Delivery

**Supported Rule**:  
When the required output is `account_index` and the starting stock includes `dictionary_attached`, the `index_accounts` tool is sufficient to complete the work order. This is evidenced by trajectory **R04**, where `index_accounts` was applied directly after inspection, producing the required `account_index` and enabling successful publication.

**Applicability**:  
This rule applies to work orders targeting the delivery of an account index, provided the workbook already includes the supplier's dictionary (`dictionary_attached`). No prior expansions (e.g., `expand_account`, `expand_store`) or mappings (`map_lines`) were required in this case.

**Unresolved Cases**:  
- **Untested Possibilities**: Whether `index_accounts` depends on unmentioned prerequisites (e.g., pre-processing of `source_rows` or `account_expanded`). The trajectory did not test scenarios where `dictionary_attached` was missing or where additional expansions were required.  
- **Ruled Out by Evidence**: The need for `map_lines` or `aggregate` in this specific case is ruled out, as their outputs (`mapped_rows`, `store_totals`) were not required for the deliverable.  

**Caveat**:  
A single example cannot establish an "always" rule. While `index_accounts` succeeded here, other configurations (e.g., missing `dictionary_attached`, nested group expansions) may require additional steps. Alternative explanations (e.g., `index_accounts` relying on implicit data in `base_worksheet`) remain plausible but untested.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: *Index Accounts, Expand Period, Map Lines, Publish*

**Supported Rule**:  
To deliver `mapped_rows` (reporting-line detail), first generate an `account_index` via `index_accounts`, then open `source_rows` via `expand_period`, and apply `map_lines` to assign reporting lines. Publish once `mapped_rows` is available.  

**Applicability**:  
This sequence succeeded in trajectory **R05** where:  
- `index_accounts` provided the account index (prerequisite for mapping).  
- `expand_period` unlocked `source_rows` (original postings).  
- `map_lines` directly produced the required `mapped_rows`.  
- Publication was valid after fulfilling the deliverable.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` or `expand_store` also unlock prerequisites? Not ruled out here.  
- **Evidence-Ruled-Out**: No need for `aggregate` or `load_dictionary` in this case, as `store_totals` and `dictionary_attached` were already in starting_stock.  

**Alternative Explanations**:  
Other tool orders (e.g., reordering `expand_period` and `index_accounts`) might work if dependencies are met, but this trajectory confirms the efficacy of the above sequence.  

**Cited Evidence**: Trajectory R05 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Work Order `ledger-r03-training-10`

**Supported Rule:**  
To deliver *reporting-line detail* (i.e., `mapped_rows`), **expand_account** and **index_accounts** must be completed before **map_lines**, and **expand_period** must be completed to expose `source_rows` as a prerequisite for mapping.  

**Applicability:**  
- **expand_account** and **index_accounts** establish account linkage (via `account_index`) required for mapping.  
- **expand_period** unlocks `source_rows`, which is mandatory for **map_lines** to operate.  
- **map_lines** directly produces the required `mapped_rows` output.  
- **publish** is valid only after `mapped_rows` is available.  

**Observations from Trajectory R10:**  
- `account_expanded` and `account_index` were prerequisites for mapping.  
- `source_rows` became available only after **expand_period** was applied.  
- **map_lines** succeeded only after all dependencies were met.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether **load_dictionary** or **expand_store** could be omitted in other configurations (not required here).  
- **Ruled Out:** Use of **aggregate** or **publish** before `mapped_rows` was generated (would void the candidate).  

**Unresolved Cases:**  
- No evidence confirms whether **index_accounts** depends on **load_dictionary** (dictionary attachment was present but unused).  
- No evidence confirms if **expand_account** and **expand_period** could be reordered without failure.  

**Trajectory Evidence:**  
- Steps 1–5 (R10) confirm the sequence: `expand_account` → `index_accounts` → `expand_period` → `map_lines` → `publish`.  
- Terminal success validates that this sequence meets the deliverable with minimal calls.  

**Alternative Explanations Preserved:**  
- Other paths (e.g., using **aggregate** first) might fail due to missing prerequisites.  
- The role of `dictionary_attached` in this case remains unproven (not used in the successful path).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Account Index Prerequisite for Mapping**

**Supported Rule**:  
The `map_lines` operation requires the `account_index` to be completed before it can succeed. This is evidenced by the voided candidate in step 4 of trajectory R16, where `map_lines` was attempted without first invoking `index_accounts`. The observation shows `account_index` was missing from available outputs at the time of mapping, leading to irreversible failure.

**Applicability**:  
This rule applies when `map_lines` is used to assign reporting lines to postings. The `account_index` (produced by `index_accounts`) is a prerequisite for mapping, as it links source accounts to supplier records. Without this index, the mapping operation cannot resolve account identifiers, causing the candidate to be voided.

**Unresolved Cases**:  
- Whether `load_dictionary` (which attaches the account dictionary) is also required before `map_lines` remains untested in this trajectory. While the dictionary was attached in step 3, the failure occurred in step 4, suggesting the index, not the dictionary, was the missing prerequisite.  
- Alternative explanations (e.g., missing `source_rows` or insufficient work units) are ruled out by the observation: `source_rows` were available after `expand_period` (step 2), and work units were sufficient (5 remaining at step 4).

**Trajectory Evidence**:  
- **R16**: `map_lines` failed after `load_dictionary` but before `index_accounts`, confirming the index is required.  
- **Observation**: `account_index` was not among available outputs at step 4, while `dictionary_attached` was present.  

**Actionable Insight**:  
Always invoke `index_accounts` before `map_lines` to ensure the account index is available for resolving postings. This avoids voiding the candidate and aligns with the dependency chain:  
`expand_period` → `index_accounts` → `map_lines` → `aggregate` (for `store_totals`).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Index Accounts Before Mapping

**Supported Rule**:  
To deliver `mapped_rows` (reporting-line assignments), first perform `index_accounts` to establish the account index linking source accounts to supplier records. This is a prerequisite for mapping operations.  

**Applicability**:  
- Observed in trajectory **R17**: `index_accounts` was successfully executed (step 2), producing `account_index` and enabling further processing.  
- The failed attempt to run `aggregate` (step 4) likely failed due to missing prerequisites (e.g., `mapped_rows` or `store_totals` were not yet available).  

**Untested Possibility**:  
Whether `map_lines` (to generate `mapped_rows`) is required after `index_accounts` remains untested in this trajectory. The evidence does not confirm if `map_lines` is necessary or if `publish` could be used directly after `index_accounts`.  

**Evidence-Ruled-Out Case**:  
Using `aggregate` before `mapped_rows` is invalid. The trajectory shows that attempting `aggregate` without the required grouping data (e.g., `mapped_rows` or `store_expanded`) caused a permanent void, ending the order.  

**Unresolved Case**:  
Whether `map_lines` is the minimal required step after `index_accounts` to fulfill the deliverable is unresolved. Alternative paths (e.g., publishing directly after `index_accounts`) are not confirmed by this data.  

**Cited Trajectory**:  
- R17: `index_accounts` succeeded (step 2), but `aggregate` failed (step 4).
</trajectory_skill>