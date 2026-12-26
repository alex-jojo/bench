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

<trajectory_skill id="R08">


### Provisional Skill: Period Expansion Enables Source Rows

**Supported Rule**:  
Expanding the period group (`expand_period`) after account and store expansions is necessary to generate the required `source_rows` output for the deliverable. This is evidenced by the trajectory where `source_rows` became available only after `expand_period` was executed (Step 3), enabling successful publication (Step 4).

**Applicability**:  
- **Prerequisite Expansions**: Account (`expand_account`) and store (`expand_store`) expansions must precede period expansion in this case, as their outputs were already available when `expand_period` was applied.  
- **Publication Dependency**: The deliverable requires `source_rows`, which is only produced by `expand_period` in this instance.  

**Unresolved Cases**:  
- It is untested whether `expand_period` alone could generate `source_rows` without prior account/store expansions. The evidence here does not rule out alternative dependencies (e.g., dictionary attachment or mapping steps).  
- Other trajectories might require different sequences or additional steps (e.g., `map_lines` or `index_accounts`) to unlock `source_rows`.  

**Cited Trajectory**:  
- **ID**: R08  
- **Observations**:  
  - `source_rows` appeared in `available_outputs` only after `expand_period` (Step 3).  
  - Publication succeeded immediately after this step, confirming `source_rows` met the deliverable.  

**Note**: This rule applies to this specific instance. A single example cannot establish universal dependencies; alternative explanations (e.g., implicit prerequisites) remain possible.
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

<trajectory_skill id="R20">


### Provisional Skill: **Expand Store and Period Groups to Enable Source Rows**

**Supported Rule**:  
To deliver the required `source_rows` output, the `expand_store` and `expand_period` operations must be performed. These expansions unlock the `source_rows` data, which is explicitly listed as a required output in the work order. The trajectory confirms that `source_rows` becomes available after `expand_store` (step 2) and `expand_period` (step 3) are completed. 

**Applicability**:  
This rule applies when the deliverable explicitly requires `source_rows` and no further processing (e.g., mapping or aggregation) is mandated. The evidence from trajectory **R20** shows that `source_rows` is available mid-processing, but the agent proceeded with unnecessary steps (`map_lines`, `aggregate`), which increased call count and led to a failed publication. 

**Unresolved Cases**:  
- **Untested Possibility**: Publishing immediately after `expand_period` (step 3) might have succeeded, as `source_rows` was already available. This would reduce calls from 6 to 3 (steps 2–3).  
- **Evidence-Ruled-Out Possibility**: The `map_lines` and `aggregate` operations were not required for the deliverable. The `source_rows` output meets the task’s target of "one original posting per row with its period, store, source account, and signed amount" without further processing.  

**Caveats**:  
A single trajectory cannot confirm that `source_rows` **always** suffices for publication. Alternative explanations (e.g., hidden dependencies on `mapped_rows` or `store_totals`) remain possible but are inconsistent with the work order’s stated requirements.
</trajectory_skill>