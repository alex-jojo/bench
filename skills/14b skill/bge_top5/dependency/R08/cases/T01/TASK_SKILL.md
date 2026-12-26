<trajectory_skill id="R02">


### Provisional Skill: Expand Account Group for Materialized Source Accounts

**Supported Rule**:  
To fulfill a work order requiring `account_expanded` (materialized source account codes), **apply `expand_account`** after ensuring `account_index` is available. This was confirmed in trajectory **R02**, where `expand_account` produced the required output, enabling successful publication.

**Applicability**:  
- **Required when**: The deliverable explicitly needs `account_expanded` (e.g., "hand off worksheet with original source account codes materialized").  
- **Prerequisite**: `account_index` must already exist (as in starting_stock).  
- **Independence**: Other expansions (e.g., `expand_period`) are **not required** for this target, though they may be performed if present in the worksheet.  

**Unresolved Cases**:  
- **Untested possibility**: Could `expand_account` be skipped if `account_expanded` is already present in starting_stock? (Not tested here.)  
- **Alternative explanation**: The `expand_period` step in R02 may have been redundant for this task but did not interfere with success.  

**Evidence**:  
- Trajectory **R02** shows `expand_account` directly enabled publication after producing `account_expanded`.  
- The evidence **rules out** the need for `map_lines` or `aggregate` in this case, as they were not used.  

**Preserve Alternatives**:  
Other expansions (e.g., `expand_store`) may be valid in different contexts but are not required here.
</trajectory_skill>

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

<trajectory_skill id="R09">


### Provisional Skill: Store Expansion Precedes Account Indexing

**Supported Rule**:  
To generate the `account_index` output, the `expand_store` operation must be executed first to unlock `source_rows` data. This is evidenced by trajectory **R09**, where `expand_store` (Step 2) was called before `index_accounts` (Step 3), enabling the required output `account_index` to be produced. The observation confirms that `source_rows` became available only after `expand_store` completed.

**Applicability**:  
This rule applies when the `account_index` is a required output and `source_rows` are not already present in the worksheet. The trajectory shows that `expand_store` is a prerequisite for `index_accounts` in this context.

**Unresolved Cases**:  
- **Untested Possibility**: Whether `expand_account` or `expand_period` might also unlock prerequisites for `index_accounts` in other configurations (not tested in this trajectory).  
- **Evidence-Ruled-Out Case**: The need to call `expand_store` *after* `index_accounts` is ruled out here, as attempting `index_accounts` without `source_rows` would void the candidate (per public instructions).  

**Alternative Explanations**:  
Other trajectories might require different expansion orders or additional steps (e.g., `load_dictionary` or `map_lines`) depending on the deliverable. This instance does not confirm universal dependencies beyond the store expansion → account indexing sequence.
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