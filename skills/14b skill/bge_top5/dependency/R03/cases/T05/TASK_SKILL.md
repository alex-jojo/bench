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

<trajectory_skill id="R06">


### Provisional Skill: **Load Dictionary, Index Accounts, Map Lines, Publish**

#### Supported Rules:
1. **Prerequisite Order**: When the required output is `mapped_rows`, first attach the account dictionary (`load_dictionary`), then build the account index (`index_accounts`), followed by mapping lines (`map_lines`). This sequence ensures dependencies (e.g., `account_index` for `map_lines`) are satisfied before final publication.
2. **Publication Trigger**: Publish immediately after generating `mapped_rows` if the worksheet meets the deliverable, as confirmed by `terminal.task_success` in this case (trajectory R06).

#### Applicability:
- **Observed Conditions**: Starting stock includes `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`). No expansions were needed, as they were already present.
- **Resource Constraints**: Sufficient work units (7 initially) to complete the sequence without exhaustion.

#### Unresolved Cases:
- **Alternative Paths**: If `account_expanded` or other groups were missing from starting stock, expansions (`expand_account`, `expand_period`, etc.) might be required first. This case does not test such scenarios.
- **Dictionary Dependency**: Assumes `load_dictionary` is always required for `index_accounts`. If the dictionary were pre-attached, this step could be skipped.

#### Evidence:
- Trajectory R06 successfully completed with 4 calls: `load_dictionary` → `index_accounts` → `map_lines` → `publish`.
- Observations confirm `mapped_rows` were generated and accepted via publication, with no irreversibly failed steps.

#### Untested Possibilities:
- Whether `load_dictionary` can be skipped if the dictionary is already attached (e.g., in starting stock).
- Whether `map_lines` could be reordered with other operations if dependencies change.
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

<trajectory_skill id="R15">


### Provisional Skill: Store Close Schedule Processing

**Supported Rule:**  
To deliver `store_totals`, **expand_store** or **expand_account** must first generate `source_rows`, which are prerequisites for **map_lines**. Subsequent **aggregate** produces the required `store_totals`.

**Applicability:**  
- **Observed Conditions (R15):**  
  - `source_rows` were missing when **map_lines** was called, causing a void.  
  - `account_expanded` and `store_expanded` were in starting_stock but did not implicitly provide `source_rows`.  
  - **index_accounts** (producing `account_index`) was applied before resolving `source_rows`, which was unnecessary for this failure.  

- **Untested Possibility:**  
  - Expanding `store_expanded` (via **expand_store**) might unlock `source_rows` for mapping.  

- **Evidence-Ruled-Out Possibility:**  
  - Directly calling **map_lines** without `source_rows` is invalid (confirmed by R15's void).  
  - **index_accounts** alone does not resolve missing `source_rows`.  

**Unresolved Cases:**  
- Whether `source_rows` are generated by **expand_store** or **expand_account** requires testing.  
- The role of `dictionary_attached` in mapping is unclear but not directly linked to this failure.  

**Action Plan for Future Tasks:**  
1. Inspect available outputs to confirm presence of `source_rows`.  
2. If absent, apply **expand_store** or **expand_account** to unlock them.  
3. Use **map_lines** to generate `mapped_rows`, then **aggregate** for `store_totals`.  
4. Avoid redundant steps like **index_accounts** unless `account_index` is explicitly required.  

**Cited Trajectory:** R15 (failed due to missing `source_rows` during **map_lines**).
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