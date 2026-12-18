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

<trajectory_skill id="R04">


### Provisional Skill: Direct Account Index Generation  
**Supported Rule**: If the `dictionary_attached` and `base_worksheet` are already available, the `index_accounts` tool can be applied directly to produce `account_index` without requiring intermediate expansions (e.g., `expand_account`, `expand_period`, `expand_store`) or mappings (`map_lines`).  

**Applicability**:  
- **Valid in this case**: The trajectory confirms that `index_accounts` succeeded immediately after `inspect`, bypassing expansions and mappings. The `dictionary_attached` (supplied in `starting_stock`) and `base_worksheet` (preloaded) provided the necessary prerequisites.  
- **Untested possibility**: If `dictionary_attached` were missing, `load_dictionary` would be required first. However, this scenario is not ruled out here, as the current evidence only validates the case where the dictionary is already present.  

**Evidence Rules Out**:  
- Expansions (e.g., `expand_account`) are unnecessary when the `index_accounts` tool can directly process the preloaded `base_worksheet` and `dictionary_attached`.  
- Mappings (`map_lines`) are not required here, as the target output (`account_index`) does not depend on source rows or reporting lines.  

**Unresolved Cases**:  
- If the `base_worksheet` or `dictionary_attached` were absent, additional steps (e.g., `load_dictionary`, `expand_account`) might be needed. This remains untested in the provided trajectory.  
- The skill does not address cases where multiple grouping keys (e.g., store, period) require aggregation (`aggregate`) after indexing.  

**Citation**: Trajectory `R04` demonstrates the validity of this rule, with `index_accounts` producing the required `account_index` in 2 calls (steps 2–4), avoiding unnecessary expansions or mappings.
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

<trajectory_skill id="R20">


### Provisional Skill: **"Map Lines and Aggregate Before Publishing"**

**Supported Rules:**  
1. **Index Accounts First:** Begin with `index_accounts` to establish the batch index (`account_index`), which is a prerequisite for mapping.  
2. **Expand Required Groups:** Expand `period` and `account` groups (`expand_period`, `expand_account`) to unlock necessary data layers.  
3. **Map Lines:** Use `map_lines` to assign reporting lines to original postings, generating `mapped_rows`.  
4. **Aggregate Totals:** Apply `aggregate` to compute totals (`store_totals`) for the requested grouping keys.  
5. **Publish Only After Completing Required Outputs:** Ensure `source_rows` (or its prerequisite `mapped_rows`) and `store_totals` are available before calling `publish`.  

**Observations from Trajectory R20:**  
- The sequence `index_accounts → expand_period → expand_account → map_lines → aggregate → publish` was executed, but publication failed.  
- `source_rows` appeared in available outputs after step 3 (`expand_account`), yet the final `publish` step was rejected. This suggests **either**:  
  - **Unresolved Case:** `source_rows` might not be the correct required output (e.g., `mapped_rows` or another step was missing).  
  - **Untested Possibility:** `expand_store` or additional steps (e.g., `load_dictionary`) could be required to finalize the worksheet.  

**Evidence Rules Out:**  
- The trajectory’s failure does not invalidate the sequence of steps (e.g., `map_lines` and `aggregate` were performed).  
- The presence of `source_rows` in step 3 indicates it is not inherently tied to `map_lines` or `aggregate`.  

**Alternative Explanations:**  
- The required output might be `mapped_rows` instead of `source_rows`, or `source_rows` requires additional processing (e.g., `expand_store`).  
- The publication rejection could stem from missing prerequisites (e.g., `dictionary_attached` or `store_expanded` not being fully utilized).  

**Applicability:**  
This skill applies to workflows requiring mapping and aggregation but **does not guarantee success** due to untested dependencies (e.g., `expand_store` or output naming conventions). Always verify required outputs via `inspect` before publishing.
</trajectory_skill>