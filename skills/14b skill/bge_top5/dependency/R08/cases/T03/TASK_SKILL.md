<trajectory_skill id="R05">


### Provisional Skill:  
**When the required deliverable is "mapped_rows" and the starting_stock includes "account_expanded", "period_expanded", and "account_index", the sequence `load_dictionary → expand_store → map_lines → publish` achieves the target with optimal call efficiency.**

#### Observations:  
- **Established conditions**:  
  - The trajectory successfully produced `mapped_rows` after `load_dictionary` (to attach the account dictionary), `expand_store` (to expose `source_rows`), and `map_lines` (to assign reporting lines).  
  - Publication was accepted (`task_success: true`) with no voided candidates or irreversibly failed steps.  
  - The initial `starting_stock` included prerequisites (`account_expanded`, `period_expanded`, `account_index`), reducing redundant processing.  

- **Untested possibilities**:  
  - Whether `expand_account` or `expand_period` could substitute for `expand_store` in this case (e.g., if `source_rows` were already accessible via another expansion).  
  - Whether `index_accounts` could be omitted if the supplier’s batch already provided a valid `account_index`.  

- **Evidence rules out**:  
  - Redundant calls to `inspect` or `aggregate` (not used here, as `mapped_rows` was the sole required output).  
  - Premature publication before `mapped_rows` was generated.  

#### Applicability:  
This sequence applies when the deliverable requires mapping source rows to reporting lines, and the worksheet lacks `source_rows` or a dictionary. Alternative paths may exist if `source_rows` are already exposed or if `load_dictionary` is unnecessary.  

#### Unresolved Cases:  
- Whether `expand_store` is strictly required if `source_rows` are already present in `starting_stock`.  
- How resource constraints (e.g., limited work units) might alter the optimal sequence in other scenarios.  

**Trajectory ID**: R05.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Mapping Workflow for Reporting-line Detail

**Supported Rule**:  
When the deliverable requires `mapped_rows` (assigning reporting lines to postings), the sequence **`index_accounts` → `load_dictionary` → `map_lines` → `publish`** is sufficient to complete the task optimally, assuming prerequisites (`source_rows`, `account_expanded`, etc.) are already present in the worksheet. This path uses exactly 4 calls and meets the target output.

**Applicability**:  
- **Confirmed**: In this case, `map_lines` directly produces the required `mapped_rows`, and no further processing (e.g., `aggregate`) is needed.  
- **Untested**: Whether alternative sequences (e.g., reordering `load_dictionary` and `index_accounts`) or additional steps (e.g., expanding groups) could also achieve the goal.  

**Unresolved Cases**:  
- **Ruled Out**: Aggregation (`aggregate`) is unnecessary here because the deliverable does not require `store_totals`.  
- **Untested**: Scenarios where the worksheet lacks prerequisites (e.g., missing `source_rows`) or where the deliverable requires both `mapped_rows` and `store_totals`.  

**Observations**:  
- Trajectory **R06** successfully used 4 calls with no wasted work units, confirming the efficiency of this sequence.  
- The `inspect` tool was not needed, as the required outputs were inferred from the initial state and processing steps.  

**Alternative Explanations**:  
- If `store_totals` were required, `aggregate` would need to be applied after `map_lines`.  
- Expansions (`expand_account`, etc.) may be redundant if groups are already open in the initial worksheet.  

This skill applies to tasks with identical prerequisites and deliverables. New cases may require validation.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expanding Period, Account, and Store Groups Enables Source Rows for Publication

**Supported Rules:**
- **Expanding period, account, and store groups** (via `expand_period`, `expand_account`, `expand_store`) **unlocks** the `source_rows` required for the deliverable. This was observed in trajectory **R08**, where these expansions made `source_rows` available, enabling successful publication without needing `map_lines` or `aggregate`.
- **Publication is valid** when `source_rows` are present, even if other outputs like `mapped_rows` or `store_totals` are missing. The terminal outcome in R08 confirms this.

**Applicability:**
- This sequence applies when the **target deliverable** is to "deliver one original posting per row with its period, store, source account, and signed amount" (as in R08's `work_order_id`: `ledger-r08-training-08`).
- Assumes **starting_stock** includes `account_index` and `dictionary_attached`, which were present in R08 and likely pre-enable group expansions.

**Unresolved Cases:**
- **Untested possibilities**: Whether `source_rows` could also be generated via `map_lines` or if `index_accounts`/`load_dictionary` are ever required for this deliverable. R08's success does not rule these out but suggests they may be redundant here.
- **Alternative explanations**: The availability of `source_rows` after expansions might depend on the supplier's base worksheet structure, which is not fully specified. Other trajectories might require different steps if the base data is incomplete.

**Caveats:**
- A single example (R08) **cannot establish an "always" rule**. This skill is provisional and context-dependent on the worksheet's initial state and deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: *Expand Account and Store, Load Dictionary, Map Lines, Then Publish*

**Supported Rules**  
- **Expand `account` and `store` groups** first to unlock `source_rows` and `account_expanded`, which are prerequisites for mapping.  
- **Load the dictionary** (`load_dictionary`) before mapping to ensure account definitions are attached.  
- **Map lines** (`map_lines`) directly produces the required `mapped_rows` output for this deliverable.  
- **Publish immediately** after `mapped_rows` is available, as no further processing is needed.  

**Applicability**  
This sequence works when the starting stock includes `account_index` and `period_expanded`, and the deliverable is `mapped_rows`. The trajectory confirms that expanding `account` and `store`, followed by `map_lines`, achieves the goal in 5 calls (optimal).  

**Unresolved Cases**  
- No evidence here about dependencies if `account_index` is missing or if the deliverable requires aggregation (`store_totals`).  
- Alternative paths (e.g., reordering expansions or skipping `load_dictionary`) are untested but not ruled out by this case.  

**Cited Evidence**  
- Trajectory **R10** shows `expand_account` → `load_dictionary` → `expand_store` → `map_lines` → `publish` succeeds with `mapped_rows` (step 4 observation).  
- `map_lines` is the only operation producing `mapped_rows` (tool description).  
- No conflicts with starting_stock items (`account_index`, `period_expanded`) in this case.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Dictionary-Driven Mapping for Reporting Lines

**Supported Rules:**
- **Load dictionary first**: The `load_dictionary` tool must be executed before `map_lines` to ensure account mappings are defined. This is confirmed by the successful attachment of `dictionary_attached` in step 2, which precedes any mapping attempt.
- **Map lines to meet deliverable**: The required output `mapped_rows` is produced by `map_lines`, which depends on `source_rows` (present in starting_stock) and the loaded dictionary. This aligns with the work order's goal of assigning reporting lines to postings.

**Applicability:**
- This sequence applies when the deliverable is `mapped_rows` and the worksheet includes `source_rows` but lacks `dictionary_attached`. The trajectory shows that failing to load the dictionary (step 2) would prevent valid mapping, while skipping `map_lines` (as in the failed aggregate step) violates the dependency chain.

**Unresolved Cases:**
- **Aggregation dependency**: The failed `aggregate` call (step 4) suggests that aggregating `store_totals` may require `mapped_rows` as input, but this is untested in the trajectory. The evidence only rules out aggregating without prior mapping.
- **Alternative paths**: The trajectory does not confirm whether `publish` could succeed with only `mapped_rows` (the deliverable) without aggregation. This remains an open possibility.

**Cited Observations:**
- Trajectory R17: `load_dictionary` (step 2) successfully attaches the dictionary, enabling subsequent mapping.
- Trajectory R17: Attempting `aggregate` (step 4) fails due to irreversible voiding, indicating missing prerequisites (likely `mapped_rows` or `store_expanded`).
</trajectory_skill>