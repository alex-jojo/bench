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

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Dependency

**Supported Rule**:  
To successfully attach the account dictionary (`dictionary_attached`), the `index_accounts` operation must be completed before invoking `load_dictionary`. This ensures the batch index linking source accounts to supplier records is available as a prerequisite.

**Applicability**:  
Observed in trajectory **R12**: The attempt to call `load_dictionary` failed after expanding account groups but before indexing accounts. This aligns with the rule that missing prerequisites (like `account_index`) void the candidate.

**Unresolved Cases**:  
- No evidence confirms whether `index_accounts` is strictly required for `load_dictionary` in all scenarios. Alternative paths (e.g., dictionary attachment without indexing) remain untested.  
- The trajectory does not clarify if `load_dictionary` could succeed with other prerequisites (e.g., `mapped_rows` or `store_totals`).  

**Key Observations**:  
- `load_dictionary` failed when called after `expand_account` and `expand_store` but before `index_accounts`.  
- The required output `dictionary_attached` was never achieved in this episode.  

**Actionable Insight**:  
Prioritize `index_accounts` before `load_dictionary` to satisfy prerequisites for dictionary attachment.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Indexing Accounts Requires Dictionary Attachment

**Supported Rule:**  
The `index_accounts` operation must be preceded by `load_dictionary` to attach the account dictionary. The trajectory shows that attempting `index_accounts` without this prerequisite caused a permanent void (observed in step 4). This establishes that the dictionary is necessary for indexing.

**Applicability:**  
If `dictionary_attached` is missing, `index_accounts` will fail. This is critical for workflows requiring account indexing, as the dictionary provides mapping data.

**Unresolved Cases:**  
- **Untested Possibility:** Could `index_accounts` succeed if `load_dictionary` is applied *after* `index_accounts`? The evidence does not rule this out, but the single-use nature of processing suggests prerequisites must be met before the operation.  
- **Alternative Explanation:** The failure might stem from an incomplete or invalid `account_index` (already present in starting_stock), but this is not confirmed. The trajectory does not test this hypothesis.

**Observations from R14:**  
- `index_accounts` caused a void, confirming it requires unmet prerequisites.  
- `load_dictionary` was never attempted, leaving its role untested.  
- The required output `source_rows` was never generated, indicating the workflow failed before publication.  

**Actionable Insight:**  
Always verify `dictionary_attached` exists before invoking `index_accounts`. This avoids voiding the candidate and ensures indexing can proceed.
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