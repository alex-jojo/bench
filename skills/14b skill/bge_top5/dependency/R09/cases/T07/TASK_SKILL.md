<trajectory_skill id="R05">


### Provisional Skill for Work Order `ledger-r09-training-05`

**Supported Rule:**  
To deliver `mapped_rows` (reporting-line detail), **load the account dictionary**, **expand the account group** (to expose `source_rows`), and **apply `map_lines`**. Publication succeeds once `mapped_rows` is available.

**Applicability:**  
- **Required Prerequisites:**  
  - `dictionary_attached` (via `load_dictionary`).  
  - `source_rows` (via `expand_account`).  
  - `account_index` (supplied in `starting_stock`).  

- **Sequence:**  
  1. Load the dictionary (`load_dictionary`).  
  2. Expand the account group (`expand_account`) to unlock `source_rows`.  
  3. Map lines (`map_lines`) to produce `mapped_rows`.  
  4. Publish when `mapped_rows` is present.  

**Unresolved Cases:**  
- **Untested Possibility:** If `source_rows` were already present in `starting_stock`, `expand_account` might be unnecessary.  
- **Evidence-Ruled-Out Case:** `expand_account` is required if `source_rows` are missing (as in this trajectory).  

**Observations from Trajectory R05:**  
- `source_rows` became available after `expand_account` was applied.  
- `map_lines` succeeded only after `source_rows` were exposed.  
- Publication was accepted immediately after `mapped_rows` was produced.  

**Alternative Explanations:**  
- If `source_rows` were preloaded (not in `starting_stock`), `expand_account` might not be needed.  
- `load_dictionary` might be optional if the workbook already contains the dictionary, but this case required it.  

**Cited Trajectory:** R05 (terminal task success, 4 optimal calls).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Index, Load, Map, Publish Sequence for Reporting-line Detail**

**Supported Rule**:  
When the required deliverable is *mapped_rows* (assigning reporting lines to postings), the necessary steps are:  
1. **Index accounts** (`index_accounts`) to link source accounts to supplier records.  
2. **Load the dictionary** (`load_dictionary`) to attach the account dictionary to the workbook.  
3. **Map lines** (`map_lines`) to assign reporting lines to source postings.  
4. **Publish** (`publish`) once `mapped_rows` is available.  

**Applicability**:  
This sequence applies when:  
- `source_rows` is present (as in starting_stock).  
- `account_index` and `dictionary_attached` are prerequisites for `map_lines`.  
- No prior expansions (e.g., `account_expanded`, `period_expanded`) are required for mapping.  

**Observations from Trajectory R06**:  
- `index_accounts` and `load_dictionary` were required to enable `map_lines`.  
- `map_lines` produced `mapped_rows`, satisfying the deliverable.  
- Publication succeeded after these steps, confirming the workflow.  

**Untested Possibilities**:  
- Could `map_lines` bypass `index_accounts` if `account_index` was pre-existing? (Not ruled out here.)  
- Might `load_dictionary` be optional if the dictionary was already attached? (Ruled out here, as `dictionary_attached` was initially missing.)  

**Reservations**:  
This rule is provisional and specific to this instance. Alternative paths (e.g., reusing prior expansions or pre-indexed data) may exist in other cases.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expand Account Group to Unlock Source Rows

**Observations:**  
In trajectory R08, expanding the account group (`expand_account`) was critical to generate `source_rows`, which is explicitly required for the deliverable ("Deliver one original posting per row..."). The `source_rows` output became available only after `expand_account` was executed (step 3), and the successful publication (step 4) depended on this output being present. The prior expansions of `store` and `period` groups (`expand_store`, `expand_period`) prepared structural prerequisites but did not directly produce the required `source_rows`.

**Supported Rule:**  
Expanding the account group is necessary to unlock `source_rows` when it is a required output. This step must occur before publication.

**Applicability:**  
This rule applies when the deliverable explicitly demands `source_rows` and the worksheet lacks them initially. The order of expansions (e.g., `store` → `period` → `account`) may vary, but `expand_account` must be completed to generate the required data.

**Unresolved Cases:**  
- **Untested Possibility:** Could `source_rows` be generated via a different pathway (e.g., without expanding the account group)?  
- **Evidence-Ruled-Out Case:** The trajectory confirms that `source_rows` is not available in the starting stock and cannot be produced without `expand_account` in this context.  

**Alternative Explanations:**  
Other trajectories might involve different dependencies (e.g., if `source_rows` were preloaded or derived from a different operation). This skill is provisional and context-specific to the observed workflow.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Account and Period Expansion for Mapping**

**Supported Rules**  
- **Prerequisite Expansion**: To generate `mapped_rows`, first expand `account` and `period` groups (via `expand_account` and `expand_period`). This unlocks `source_rows` and ensures data alignment for reporting-line assignment.  
- **Dictionary Attachment**: `load_dictionary` must precede `map_lines` to ensure account mappings are valid.  
- **Reuse Existing Outputs**: If `account_index` is in `starting_stock`, skip `index_accounts` (confirmed in this case).  
- **Direct Publication**: After `map_lines` produces `mapped_rows`, `publish` completes the order without requiring aggregation or further expansions.  

**Applicability**  
- This sequence applies when the deliverable is `mapped_rows` and `starting_stock` includes `account_index` and `store_expanded`.  
- Avoids redundant operations like `aggregate` or `expand_store` (not needed here).  

**Unresolved Cases**  
- **Untested Order Variations**: Could `expand_period` and `expand_account` be reversed? (Not ruled out; this trajectory only confirms the observed order.)  
- **Alternative Tools**: Is `load_dictionary` strictly required if `account_index` is already present? (Not tested; this case assumes it is.)  

**Cited Evidence**  
- Trajectory R10 successfully used `expand_account` → `load_dictionary` → `map_lines` → `publish` (steps 3–5).  
- `account_index` was in `starting_stock`, so `index_accounts` was unnecessary.  
- `aggregate` and `expand_store` were unused, as `mapped_rows` met the deliverable.  

**Note**: A single trajectory cannot confirm universal rules (e.g., "always expand account first"), but this pattern is consistent with the observed conditions.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Account Expansion Precedes Mapping

**Supported Rules**  
- **Prerequisite for Mapping**: The `map_lines` tool requires `source_rows` to be available, which are generated by expanding the account group via `expand_account`.  
- **Observational Evidence**: In trajectory **R15**, the agent attempted `map_lines` without first expanding the account group. The `available_outputs` at that step did not include `source_rows`, leading to a `candidate_void` and task failure.  
- **Resource Constraints**: The starting_stock included `account_index` (from the supplier) but not `account_expanded`, which is required to expose `source_rows`.  

**Applicability**  
- **Mandatory Sequence**: To apply `map_lines`, first invoke `expand_account` to generate `account_expanded`, which provides the necessary `source_rows`.  
- **Alternative Paths**: Unconfirmed—could `expand_period` or `expand_store` indirectly expose `source_rows`? Evidence rules this out; `source_rows` are explicitly tied to account expansion in the tool descriptions.  

**Unresolved Cases**  
- **Work Unit Efficiency**: The trajectory used 4 calls but required 5 for success. Could `expand_account` and `map_lines` have been combined with other steps (e.g., `aggregate`) to meet the minimum call threshold? Not tested here.  
- **Dictionary Attachment**: `load_dictionary` was successfully applied, but its interaction with `map_lines` (e.g., resolving reporting lines) remains unverified in this case.  

**Citations**  
- Trajectory **R15**: `map_lines` failed due to missing `source_rows`, which are only produced by `expand_account`.  
- Public interface: `map_lines` requires `source_rows`, and `expand_account` produces `account_expanded` (a prerequisite for `source_rows`).  

**Conclusion**  
Always expand the account group (`expand_account`) before mapping lines (`map_lines`) to ensure `source_rows` are available. This avoids voiding the candidate and meets the dependency chain for aggregation and publication.
</trajectory_skill>