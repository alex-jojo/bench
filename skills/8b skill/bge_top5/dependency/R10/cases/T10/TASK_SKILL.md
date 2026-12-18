<trajectory_skill id="R01">


### Provisional Skill: Store Expansion for Direct Output Delivery  
**Supported Rule**: If the required output is `store_expanded` and the worksheet already contains `base_worksheet`, then performing `expand_store` followed by `publish` suffices to meet the deliverable.  
**Applicability**: Valid when the target explicitly requires `store_expanded` and no other grouping expansions (e.g., `account_expanded`, `period_expanded`) are needed.  
**Unresolved Cases**:  
- **Untested Possibility**: Could `store_expanded` be achieved via a chain involving `map_lines` or `aggregate` in other contexts?  
- **Evidence Rules Out**: This trajectory demonstrates that `expand_store` alone produces `store_expanded` without requiring intermediate steps like `index_accounts` or `load_dictionary`.  
**Observations**:  
- Trajectory R01 confirms `expand_store` directly generates `store_expanded` (step 2).  
- Publication succeeds immediately after (step 4), indicating no further processing was needed.  
**Note**: This rule is instance-specific; other work orders may require additional steps (e.g., `map_lines` for reporting lines).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Mapped Rows Generation via Indexing and Expansion

**Supported Rules:**  
1. **Prerequisite Order:** To produce `mapped_rows`, first execute `index_accounts` to build the account index, then `expand_account` to open the account group. This sequence ensures the necessary data linkage and structure for mapping.  
2. **Final Publication:** Once `mapped_rows` is generated, use `publish` to submit the worksheet, as it meets the deliverable requirement.  

**Applicability:**  
- Valid when `account_expanded` is initially missing (as in this trajectory) and `dictionary_attached` is already available.  
- Requires `source_rows` to be present for mapping (implied by the tool's dependency).  

**Unresolved Cases:**  
- **Alternative Paths:** If `account_expanded` were already available, `expand_account` might be skipped. However, this trajectory rules out skipping it due to its absence in `starting_stock`.  
- **Other Expansions:** The success here does not confirm whether `expand_period` or `expand_store` are always required, as they were pre-supplied in this case.  

**Citation:**  
Trajectory `R05` demonstrates that the sequence `index_accounts → expand_account → map_lines → publish` achieves the target output under the given conditions. The evidence excludes alternative paths that omit `expand_account` when it is initially missing.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting-line Assignment Workflow  
**Rule:** To deliver `mapped_rows` for reporting-line detail, **load the dictionary** (`load_dictionary`) first to attach the account dictionary, then **index accounts** (`index_accounts`) to link source accounts to supplier keys, followed by **mapping lines** (`map_lines`) to assign reporting lines. Finally, **publish** the worksheet once `mapped_rows` is generated.  

**Applicability:** This sequence is required **if the dictionary is not already attached** (as in the trajectory `R06`, where `dictionary_attached` was initially missing). It assumes the starting stock includes `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  

**Untested Possibility:** If the dictionary is already attached (e.g., via prior steps or supplier data), `load_dictionary` may be skipped. However, this trajectory rules out skipping `index_accounts` or `map_lines` in this context.  

**Alternative Explanations:**  
- If `account_index` or `mapped_rows` are already present, steps may be reordered or omitted.  
- The order of `expand_account`, `expand_period`, and `expand_store` might vary without affecting the final output, as they are independent legal operations.  

**Citation:** Trajectory `R06` demonstrates success with this sequence, achieving the target in 4 calls. The terminal outcome confirms `mapped_rows` was valid and accepted for publication.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Sequential Processing for Store Totals**  
**Supported Rule**: To deliver `store_totals`, first execute `index_accounts` to create `account_index`, then `map_lines` to generate `mapped_rows`, followed by `aggregate` to produce `store_totals`. Finalize with `publish` once all required outputs are present.  

**Applicability**:  
- **Established by Trajectory R07**: The sequence `index_accounts → map_lines → aggregate → publish` successfully generated the required deliverable (`store_totals`) without voiding the candidate.  
- **Prerequisite Dependency**: `aggregate` requires both `account_index` (from `index_accounts`) and `mapped_rows` (from `map_lines`) to function.  

**Unresolved Cases**:  
- **Alternative Order**: Could `expand_account`/`expand_period`/`expand_store` be used before `index_accounts`? Trajectory R07 did not test this, but the initial `starting_stock` already included expanded groups, so their omission may not invalidate the rule.  
- **Skipped Steps**: What if `inspect` is used to verify outputs mid-process? Trajectory R07 skipped it, but the success suggests it’s optional if outputs are already confirmed.  

**Excluded Possibility**:  
- **Direct Aggregation**: Attempting `aggregate` before `index_accounts` or `map_lines` would fail (as seen in the public instructions: missing prerequisites void the candidate).  

**Note**: This rule applies to the specific conditions of Trajectory R07. Other workflows may require additional steps (e.g., expansions) depending on initial state.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: **Direct Dictionary Attachment for Batch Handoff**

**Supported Rule**:  
If the required output is `dictionary_attached` and the worksheet already contains the supplier's batch (`base_worksheet`), then **loading the dictionary** (`load_dictionary`) is sufficient to fulfill the deliverable, followed by **publication** (`publish`). This avoids unnecessary expansions (e.g., `expand_account`, `expand_period`, `expand_store`) or mappings (e.g., `map_lines`, `index_accounts`) when the dictionary is already attached.

**Applicability**:  
This rule applies to work orders where:  
1. The target explicitly requires `dictionary_attached` as the sole deliverable.  
2. The `base_worksheet` and `starting_stock` include the supplier's batch.  
3. No grouping or mapping operations (e.g., `aggregate`, `map_lines`) are needed for the deliverable.  

**Unresolved Cases**:  
- **Untested Possibility**: If the dictionary requires additional validation (e.g., linking to account indices), further steps like `index_accounts` might be necessary.  
- **Ruled Out**: Expansions (e.g., `expand_account`) are unnecessary here, as the trajectory succeeded without them.  

**Observations**:  
- Trajectory `R09` achieved success by directly loading the dictionary and publishing, bypassing other tools.  
- The `load_dictionary` step alone completed the required output (`dictionary_attached`), confirming its sufficiency for this case.  

**Caveat**:  
This rule is provisional and derived from a single instance. It does not generalize to cases requiring aggregation, mapping, or expanded groups. Always verify prerequisites (e.g., `source_rows`, `account_index`) if additional steps are needed.
</trajectory_skill>