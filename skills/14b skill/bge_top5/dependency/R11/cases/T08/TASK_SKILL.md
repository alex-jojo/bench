<trajectory_skill id="R05">


### Provisional Skill: **Map Lines After Period Expansion for Reporting-Line Detail**

**Supported Rules:**  
- When the deliverable requires `mapped_rows` (e.g., "Reporting-line detail"), **expand the period group** first to unlock `source_rows`, which are prerequisites for `map_lines`.  
- **Index accounts** (`index_accounts`) must be performed before mapping if the `account_index` is not already present in `starting_stock`.  
- **Avoid expanding store or account groups** unless explicitly required by missing outputs (e.g., `store_expanded` or `account_expanded` are already in `starting_stock`).  

**Applicability:**  
This sequence was validated in trajectory **R05** (successful task). The steps `index_accounts → expand_period → map_lines → publish` achieved the target output `mapped_rows` with minimal calls.  

**Unresolved Cases:**  
- **Untested possibility:** Could `expand_account` or `load_dictionary` also unlock prerequisites for `map_lines`? (Not ruled out here, as this trajectory did not test alternatives.)  
- **Evidence rules out:** Expanding `store` or `account` groups was unnecessary here, as their outputs were already present in `starting_stock`.  

**Alternative Explanations:**  
- If `source_rows` were missing due to a different cause (e.g., unexpanded period), the same rule applies. However, other configurations (e.g., missing `account_index`) might require `index_accounts` before mapping.  

**Cited Trajectory:** R05 (terminal task_success, 4/4 steps correct).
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

<trajectory_skill id="R07">


### Provisional Skill: **Index Accounts → Map Lines → Aggregate → Publish**

**Supported Rules**  
- **Prerequisite Sequence**: The trajectory confirms that `index_accounts` (to create `account_index`) must precede `map_lines` (to generate `mapped_rows`), which in turn must precede `aggregate` (to produce `store_totals`). This sequence satisfies the dependency chain required for publication.  
- **Publication Trigger**: When `store_totals` is available and matches the deliverable (`"Deliver one signed total per period, store and reporting line"`), `publish` succeeds.  

**Applicability**  
- This sequence applies when the worksheet starts with `starting_stock` including `source_rows`, `account_expanded`, `period_expanded`, and `store_expanded`, and the required outputs `account_index`, `mapped_rows`, and `store_totals` are missing.  

**Unresolved Cases**  
- **Alternative Orders**: The evidence does not rule out reordering independent operations (e.g., `load_dictionary` or `inspect`) but confirms that `index_accounts → map_lines → aggregate` is necessary for `store_totals`.  
- **Edge Cases**: Whether partial expansions (e.g., only `expand_store` vs. all three expansions) could suffice remain untested.  

**Evidence**  
- Trajectory **R07** demonstrates this sequence completed in 4 calls with 100% efficiency (`qualified_call_efficiency`: 1.0).  
- Observations show `aggregate` failed if called before `map_lines` (prerequisite missing), but this case avoided that by following the sequence.  

**Untested Possibility**  
- Could `aggregate` bypass `map_lines` if `mapped_rows` were already present? The evidence does not address this.  

---  
This skill is provisional and context-dependent on the initial worksheet state and deliverable requirements.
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