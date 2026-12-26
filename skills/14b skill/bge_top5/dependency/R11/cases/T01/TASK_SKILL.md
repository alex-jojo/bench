<trajectory_skill id="R04">


### Provisional Skill: Index Accounts for Account Index Delivery

**Supported Rule**:  
When the required deliverable is the `account_index` (as in work order `ledger-r11-training-04`), the `index_accounts` tool must be applied to generate the output. This is confirmed by the trajectory where `index_accounts` was the only processing step needed to fulfill the target, followed by publication.

**Applicability**:  
- **Observations**: The trajectory establishes that `index_accounts` produces `account_index` directly (step 2). Inspection confirmed the output was available before publication (step 3).  
- **Untested Possibility**: Other operations (e.g., `expand_account`, `map_lines`) might be prerequisites in different configurations, but this case does not require them.  
- **Evidence-Ruled-Out Cases**: Operations like `aggregate` or `load_dictionary` are unnecessary here, as their outputs (`store_totals`, `dictionary_attached`) were already present in the starting stock or irrelevant to the target.

**Unresolved Cases**:  
This example does not confirm whether `index_accounts` always requires prior expansions (e.g., `expand_account`) or if the `dictionary_attached` state affects its execution. Alternative explanations (e.g., `dictionary_attached` preloaded necessary mappings) remain plausible but untested here.

**Cited Trajectory**:  
- **ID**: R04  
- **Key Observations**:  
  - `index_accounts` completed successfully (step 2), producing `account_index`.  
  - Publication succeeded after confirming `account_index` was available (step 4).  
  - No expansions or mappings were required for this task.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Map Lines After Dictionary and Indexing for Reporting-line Detail**

**Supported Rules**  
- **Required Output Dependency**: To deliver `mapped_rows`, first attach the account dictionary (`load_dictionary`) and build the account index (`index_accounts`). These prerequisites enable `map_lines` to assign reporting lines to source accounts.  
- **Minimal Processing Path**: The trajectory confirms that `load_dictionary` → `index_accounts` → `map_lines` → `publish` completes the task in 4 calls, using the fewest steps. No expansions or aggregations were needed because `account_expanded`, `period_expanded`, and `store_expanded` were already in `starting_stock`.  

**Applicability**  
- This sequence applies when the deliverable is `mapped_rows` and the worksheet already contains expanded groups (`account_expanded`, etc.).  
- **Untested Possibility**: Could `index_accounts` precede `load_dictionary`? The evidence does not rule this out, but the successful trajectory used the order above.  
- **Ruled Out**: Expansions (`expand_account`, `expand_period`, `expand_store`) and aggregation (`aggregate`) were unnecessary here, as their outputs were already present in `starting_stock`.  

**Unresolved Cases**  
- Alternative paths (e.g., reordering `load_dictionary` and `index_accounts`) are not tested in this trajectory.  
- Whether `map_lines` could reuse partially completed outputs if interrupted is unspecified.  

**Cited Evidence**  
- Trajectory **R06** successfully achieved `mapped_rows` via the above steps, with `publish` accepting the worksheet.  
- Observations confirm `dictionary_attached` and `account_index` were prerequisites for `map_lines`.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Mapping Workflow for Reporting-Line Assignment**

**Supported Rule:**  
When the deliverable requires `mapped_rows` (assigning reporting lines to source accounts), the sequence **expand_store → index_accounts → expand_period → map_lines → publish** is effective. This order ensures prerequisites like `source_rows` (from `expand_period`) and `account_index` (from `index_accounts`) are available before mapping.

**Applicability:**  
- **Required Output:** `mapped_rows` (as in this trajectory).  
- **Prerequisites:** `account_expanded`, `dictionary_attached`, and `base_worksheet` (initially supplied).  
- **Critical Steps:**  
  - `expand_store` and `expand_period` unlock structural data (`store_expanded`, `source_rows`).  
  - `index_accounts` links accounts to supplier records.  
  - `map_lines` applies reporting lines to postings.  

**Unresolved Cases:**  
- **Untested Possibilities:** Could `expand_account` or `load_dictionary` be reordered? Not ruled out here.  
- **Ruled Out:** Aggregation (`aggregate`) is unnecessary for this deliverable (target is `mapped_rows`, not `store_totals`).  

**Observations from R10:**  
- `expand_period` was required to generate `source_rows`, a prerequisite for `map_lines`.  
- `index_accounts` must precede `map_lines` to ensure account-to-record linkage.  
- Publication succeeded only after `mapped_rows` was explicitly produced.  

**Limitations:**  
This trajectory does not confirm whether alternative sequences (e.g., `expand_account` first) would also work. Further testing is needed to generalize beyond this case.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Account Index Dependency

**Observations:**  
- In trajectory **R12**, attempting `index_accounts` immediately voided the candidate and ended the order.  
- At the time of failure, the worksheet had `account_expanded` (from starting_stock) but **no evidence of `dictionary_attached`** (the output of `load_dictionary`).  
- The required output `account_index` was never produced, and the task failed despite completing expansions (`store_expanded`, `period_expanded`, `source_rows`).  

**Supported Rule:**  
To execute `index_accounts` successfully, **`load_dictionary` must be performed first** to attach the account dictionary (`dictionary_attached`). This is implied by the irreversible failure when `index_accounts` was called without this prerequisite.  

**Untested Possibility:**  
The failure might also depend on other prerequisites (e.g., `account_expanded` being incomplete or misaligned with the dictionary). However, the evidence **rules out** the possibility that `index_accounts` can proceed without `dictionary_attached`.  

**Alternative Explanations Preserved:**  
- The supplier’s batch might have contained incomplete account data, but this is not confirmed.  
- The `account_expanded` state might require further processing (e.g., mapping) before indexing, but the tool descriptions do not specify this dependency.  

**Applicability:**  
For tasks requiring `account_index`, prioritize `load_dictionary` before `index_accounts`. This aligns with the observed failure in R12 and the tool’s description of `index_accounts` as dependent on supplier record keys.  

**Unresolved Case:**  
Whether `map_lines` or other operations are required before `index_accounts` remains untested in this trajectory.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Indexing Accounts for Batch Delivery

**Supported Rule**:  
To deliver the batch index (`account_index`), the `index_accounts` tool **must be applied** after ensuring the worksheet contains `account_expanded` (already in starting_stock). This step is **required** for publication, as evidenced by the failed attempt in trajectory **R19** where `index_accounts` was never called, and the required output `account_index` was missing.

**Applicability**:  
- **Confirmed Prerequisite**: `account_expanded` is present in starting_stock (per the work order).  
- **Critical Missing Step**: Trajectory **R19** failed because `index_accounts` was not invoked, directly preventing the generation of `account_index`.  
- **Publication Dependency**: The `publish` tool rejected the worksheet due to incomplete required outputs, confirming that `account_index` is a mandatory deliverable.

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: Expanding periods (`expand_period`) or inspecting the worksheet does **not** substitute for `index_accounts` (trajectory R19’s steps failed despite these actions).  
- **Unconfirmed**: Whether `load_dictionary` or `map_lines` are prerequisites for `index_accounts` (not tested in this trajectory).  

**Alternative Explanations**:  
- The supplier’s batch might already contain implicit indexing, but the trajectory shows no evidence of this.  
- The `account_expanded` state might require further processing (e.g., dictionary attachment), but this is not explicitly mandated by the tool descriptions.  

**Actionable Insight**:  
Always invoke `index_accounts` when `account_expanded` is present and `account_index` is a required output. Avoid redundant expansions (e.g., `expand_period`) unless explicitly needed for downstream operations.
</trajectory_skill>