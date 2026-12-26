<trajectory_skill id="R05">


### Provisional Skill: Map Lines for Reporting-Line Detail

**Supported Rule**:  
When the required output is `mapped_rows` (assigning reporting lines to source accounts), the necessary steps are:  
1. **Load the account dictionary** (if not already attached) to enable accurate mapping.  
2. **Expand the period group** (if not already expanded) to ensure temporal context is available.  
3. **Apply `map_lines`** to assign reporting lines to original postings.  

**Applicability**:  
This rule applies when the work order targets "reporting-line detail" and the starting stock includes `source_rows` (as in trajectory R05). The `map_lines` tool is sufficient to meet the deliverable if prerequisites (dictionary, period expansion) are met.  

**Observations from R05**:  
- `load_dictionary` and `expand_period` were required to prepare for `map_lines`.  
- `map_lines` directly produced the required `mapped_rows`, enabling publication.  
- No need to expand accounts/stores or index accounts, as these were already in starting stock.  

**Unresolved Cases**:  
- **Untested possibility**: If `source_rows` were missing, expanding a store or account group might be necessary.  
- **Evidence rules out**: Aggregation (`aggregate`) or indexing (`index_accounts`) are unnecessary here, as the deliverable does not require store totals or supplier record linkage.  

**Alternative Explanations**:  
- If `dictionary_attached` or `period_expanded` were already present in starting stock, they could be skipped.  
- Other expansions (e.g., `expand_account`) might be required in cases where account-specific mappings are needed, but this was not the case here.  

**Trajectory ID**: R05 (successful, optimal).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting Line Assignment Workflow

**Supported Rules:**  
- To deliver `mapped_rows` (reporting-line detail), **index_accounts** must first link source accounts to supplier keys, **load_dictionary** must attach the account dictionary, and **map_lines** must assign reporting lines to source postings.  
- **Publish** only after `mapped_rows` is available and all prerequisites are satisfied.  

**Applicability:**  
- This sequence applies when the worksheet includes `source_rows` and requires mapping to reporting lines. The trajectory confirms that `index_accounts`, `load_dictionary`, and `map_lines` are necessary steps here.  

**Unresolved Cases:**  
- Whether `load_dictionary` is always required (e.g., if the dictionary is already attached via `starting_stock`).  
- Whether alternative paths (e.g., skipping expansions) could achieve the same result if `account_expanded`/`period_expanded`/`store_expanded` are not needed.  

**Evidence from Trajectory R06:**  
- Observations confirm that `index_accounts` (step 1), `load_dictionary` (step 2), and `map_lines` (step 3) were required to produce `mapped_rows`, which enabled successful publication (step 4).  
- The evidence **rules out** the need for `aggregate` or expansions (`expand_account`, etc.) in this case, as they were not used.  
- A single example (R06) cannot establish that these steps are universally required, but they are **sufficient for this task**.  

**Alternative Explanations:**  
- If `dictionary_attached` were already present in `starting_stock`, `load_dictionary` might be skipped.  
- If `account_index` were precomputed, `index_accounts` could be omitted. However, the trajectory shows these steps were needed here.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Dictionary-Indexed Aggregation Workflow

**Supported Rule**:  
When the starting_stock includes `account_expanded`, `period_expanded`, `store_expanded`, and `source_rows`, the required `store_totals` can be achieved via the sequence:  
`load_dictionary` → `map_lines` → `aggregate` → `publish`.  

**Applicability**:  
This sequence is valid when:  
- The account dictionary is missing (requires `load_dictionary`).  
- `mapped_rows` are needed to generate `store_totals` via aggregation.  
- No prior expansions (e.g., `expand_account`, `expand_period`) are required, as their outputs are already in starting_stock.  

**Observations from R07**:  
- `load_dictionary` attached the dictionary, enabling `map_lines` to assign reporting lines.  
- `map_lines` generated `mapped_rows`, which fed into `aggregate` to produce `store_totals`.  
- Publication succeeded after all required outputs were present.  

**Untested Possibilities**:  
- Whether `expand_account`/`expand_period` would be required if starting_stock lacked their outputs (not tested here).  
- Alternative orders (e.g., `index_accounts` before `map_lines`) are unexplored.  

**Evidence-Ruled-Out Cases**:  
- Redundant expansions (e.g., `expand_store`) are unnecessary when `store_expanded` is already in starting_stock.  
- Direct aggregation from `source_rows` without `map_lines` is invalid (requires `mapped_rows`).  

**Note**: This rule applies to this instance but may not generalize to cases where starting_stock lacks expanded groups or the dictionary.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: **Expand Period to Enable Indexing**

**Supported Rule:**  
To generate the `account_index`, first expand the period group to obtain `source_rows`, as this is a prerequisite for `index_accounts`. This step is critical when `source_rows` are not present in the initial worksheet.

**Applicability:**  
- **Observed Case (Trajectory R09):**  
  The `source_rows` were missing initially. Expanding the period group (`expand_period`) added `source_rows`, enabling the `index_accounts` operation to produce the required `account_index`. This sequence was necessary for publication.  

- **Untested Possibility:**  
  If `source_rows` were already available in the worksheet (e.g., via a different expansion or supplier input), `expand_period` might be skipped. However, this trajectory confirms that `expand_period` is required when `source_rows` are absent.  

**Evidence Rules Out:**  
- Direct use of `index_accounts` without first obtaining `source_rows` via `expand_period` (as attempted in this case, but only after `expand_period` was executed).  

**Unresolved Cases:**  
- Whether other expansions (e.g., `expand_account` or `expand_store`) could indirectly provide `source_rows` in different contexts. This trajectory does not test such alternatives.  

**Action Plan:**  
1. Inspect the worksheet to confirm presence of `source_rows`.  
2. If missing, call `expand_period` to unlock `source_rows`.  
3. Apply `index_accounts` to generate `account_index`.  
4. Publish once the required output is present.  

**Note:** A single trajectory cannot confirm universal dependencies, but this pattern holds for cases where `source_rows` are not preloaded.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Index Accounts After Expanding Account Group

**Supported Rule**:  
The evidence establishes that applying `index_accounts` without first expanding the account group (`expand_account`) results in an irreversible failure (candidate void). This is confirmed by the trajectory where `index_accounts` was called at step 4, leading to `candidate_voided: true` and termination of the order.

**Applicability**:  
- **Required Prerequisite**: `expand_account` must be executed before `index_accounts`.  
- **Observation**: In trajectory R14, `index_accounts` failed because `account_expanded` was not in `available_outputs` (it was missing initially and never produced).  

**Untested Possibilities**:  
- Whether `expand_account` followed by `index_accounts` would succeed (not tested in this trajectory).  
- Whether other steps (e.g., `map_lines` or `load_dictionary`) are required for the deliverable `source_rows` (not addressed here).  

**Alternative Explanations**:  
- The failure might also stem from missing prerequisites for `index_accounts` beyond `account_expanded` (e.g., incomplete data mapping or dictionary attachment).  
- The `source_rows` deliverable might require `map_lines` to assign reporting lines, but this was not attempted in the trajectory.  

**Cited Evidence**:  
- Trajectory R14: `index_accounts` caused `candidate_voided: true` when `account_expanded` was not available.  
- Initial `available_outputs` included `account_index` but not `account_expanded`, indicating the expansion step was unperformed.  

**Actionable Guidance**:  
Always perform `expand_account` before `index_accounts` to avoid voiding the candidate. Prioritize expansions (`expand_store`, `expand_period`, `expand_account`) to unlock prerequisites for indexing and mapping.
</trajectory_skill>