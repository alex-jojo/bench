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

<trajectory_skill id="R19">


### Provisional Skill: **Account Index Generation Dependency**

**Supported Rule**:  
To fulfill the "account_index" deliverable, the `index_accounts` tool must be executed **after** the `expand_account` operation. This ensures the batch index linking source accounts to supplier record keys is produced.  

**Applicability**:  
This rule applies when the target deliverable explicitly requires `account_index`, and the starting_stock includes `store_expanded`/`period_expanded` (required for group expansion). The `expand_account` tool must first open the account group before `index_accounts` can generate the index.  

**Observations**:  
- **Trajectory R19** failed to call `index_accounts`, leading to a rejected publication. The `account_index` output was missing, even though `account_expanded` was present.  
- The `inspect` step confirmed `account_expanded` was available, but the critical `index_accounts` step was omitted.  
- The terminal outcome explicitly rules out publishing without completing the required output (`account_index`).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `load_dictionary` or `map_lines` indirectly enable `index_accounts`?  
- **Evidence Rules Out**: The trajectory’s failure confirms that `index_accounts` is a mandatory step for `account_index`, independent of other tools.  

**Alternative Explanations**:  
- If `index_accounts` is skipped, the worksheet lacks the required output, leading to publication rejection.  
- The order of operations (e.g., expanding groups before indexing) is critical but not explicitly validated in this case.  

**Key Constraint**:  
Publication is irreversible and requires all target outputs to be present. Missing steps like `index_accounts` will void the candidate, as seen in R19.
</trajectory_skill>