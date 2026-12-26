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

<trajectory_skill id="R15">


### Provisional Skill: Mapping Dependencies

**Supported Rule:**  
The `map_lines` operation requires `source_rows` to be available in the worksheet. If `source_rows` are missing, applying `map_lines` voids the candidate and ends the order.

**Applicability:**  
- Observed in trajectory **R15**: The attempt to call `map_lines` failed because `source_rows` were not present in the initial `starting_stock` or generated during the steps. This is confirmed by the terminal observation where the operation caused a `candidate_void` due to missing prerequisites.  
- The `source_rows` input is critical for `map_lines` (as per tool description: "Assign a reporting line to each original posting"). Without this input, the operation cannot proceed.

**Unresolved Cases:**  
- **Untested Possibility:** Could `source_rows` be generated by expanding a period or store group (e.g., via `expand_period` or `expand_store`)? The trajectory does not test this, as the available outputs only included `account_expanded`, `store_expanded`, and `dictionary_attached`.  
- **Alternative Explanations:** The absence of `source_rows` might stem from incomplete initial setup (e.g., missing supplier batch data). However, the public task context states that "the base worksheet already contains the supplier's batch," implying `source_rows` should be available by default. This discrepancy remains unresolved.  

**Actionable Insight:**  
Always verify the presence of `source_rows` before invoking `map_lines`. If absent, investigate whether expansions or supplier data loading (e.g., `expand_period`, `load_dictionary`) can generate the required input.
</trajectory_skill>