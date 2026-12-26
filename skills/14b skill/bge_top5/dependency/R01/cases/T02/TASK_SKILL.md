<trajectory_skill id="R04">


### Provisional Skill: Dictionary Attachment for Batch Handoff

**Supported Rule**:  
When the required deliverable is to attach a dictionary to the worksheet (`dictionary_attached`), and the starting stock lacks this output, the `load_dictionary` tool must be applied before publication. This action is necessary to fulfill the target of the work order, as evidenced by trajectory **R04**, where `load_dictionary` was executed to generate `dictionary_attached` and enable successful publication.

**Applicability**:  
This rule applies when:  
- The work order explicitly requires `dictionary_attached` as a deliverable.  
- The starting stock does not already include `dictionary_attached`.  
- No prior operation (e.g., supplier batch) has already attached the dictionary.  

**Observations from R04**:  
- Initial `available_outputs` included `account_index` and `base_worksheet`, but not `dictionary_attached`.  
- Applying `load_dictionary` added `dictionary_attached` to the worksheet.  
- Publication succeeded only after this output was present.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Whether alternative workflows (e.g., expanding groups first) could coexist with dictionary attachment. The trajectory does not rule out such steps but shows they were unnecessary here.  
- **Ruled Out**: The need for `map_lines`, `aggregate`, or expansion tools (`expand_account`, etc.) in this specific case, as the deliverable was achieved without them.  

**Unresolved Cases**:  
- Whether `load_dictionary` is universally required for all dictionary-handoff tasks (this instance alone does not generalize).  
- Whether prior supplier operations could have pre-attached the dictionary, avoiding the need for `load_dictionary`.  

**Cited Trajectory**: R04 (successful handoff via `load_dictionary`).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Dictionary-Driven Mapping to Aggregation**

**Supported Rules**  
- **Sequence Dependency**: To produce `store_totals`, first load the account dictionary (`load_dictionary`), then map source rows to reporting lines (`map_lines`), and finally aggregate by grouping keys (`aggregate`). This sequence ensures prerequisites (e.g., dictionary attachment, mapped rows) are met before aggregation.  
- **Prerequisite Validation**: The trajectory confirms that `map_lines` requires `dictionary_attached` (loaded via `load_dictionary`), and `aggregate` depends on `mapped_rows`. Skipping these steps voids the candidate.  

**Applicability**  
- **When**: The deliverable requires `store_totals` and the starting stock lacks `dictionary_attached` or `mapped_rows`.  
- **Observations**: In trajectory **R07**, the successful path used `load_dictionary` → `map_lines` → `aggregate` → `publish` with no redundant steps.  

**Unresolved Cases**  
- **Untested Alternatives**: Could `index_accounts` replace `load_dictionary` if the supplier’s batch already links accounts to keys? (Not tested here; `index_accounts` was unused in R07.)  
- **Conditional Dependencies**: If starting stock included `mapped_rows` or `dictionary_attached`, the sequence might be shortened.  

**Evidence-Ruled-Out Possibilities**  
- **Skipping `load_dictionary`**: The trajectory shows that without `dictionary_attached`, `map_lines` fails (as seen in the initial missing outputs).  

**Note**: A single trajectory (e.g., R07) does not confirm universal rules. For example, if `expand_store` or `expand_period` were required, they would appear in the starting stock or steps. Here, they were pre-provided, so unused.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Account Mapping Workflow**

**Supported Rule**:  
When the deliverable requires assigning reporting lines to source accounts (`mapped_rows`), the sequence **`expand_account` → `load_dictionary` → `map_lines`** is necessary to prepare and apply the mapping. This is supported by trajectory **R10**, where these steps generated the required output and enabled successful publication.

**Applicability**:  
- **Prerequisites**: The worksheet must already contain `account_index` (from starting_stock) and `period_expanded` (as in R10).  
- **Dependencies**: `expand_account` unlocks `source_rows`, which are required for `map_lines`. `load_dictionary` provides the reference data for mapping.  

**Unresolved Cases**:  
- Whether `expand_store` or `load_dictionary` can be reordered (e.g., loading the dictionary before expanding accounts) is untested here.  
- The necessity of `expand_period` or `aggregate` in similar workflows remains unproven, as they were unused in this case.  

**Observations from R10**:  
- `expand_account` and `load_dictionary` enabled `map_lines` to produce `mapped_rows`, fulfilling the deliverable.  
- The evidence rules out the need for `aggregate` or `expand_period` in this specific task.  

**Alternative Explanations**:  
- If `source_rows` were already available without `expand_account`, the mapping step might bypass account expansion. However, this case confirms the current workflow.
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: Dictionary Attachment Prerequisite

**Supported Rule**:  
Attaching the account dictionary (`dictionary_attached`) requires first building the account index (`account_index`) using `index_accounts`. This step ensures the mapping between source accounts and supplier keys is established before the dictionary can be applied.

**Applicability**:  
- **Required for**: Any task where `dictionary_attached` is the target output.  
- **Prerequisite Check**: If `account_index` is not present in `available_outputs`, `load_dictionary` will fail (as observed in trajectory **R12**, step 4).  

**Unresolved Cases**:  
- The public interface does not explicitly document `index_accounts` as a prerequisite for `load_dictionary`. Alternative explanations (e.g., dictionary attachment being independent of indexing) are possible but ruled out by the failure in **R12**.  

**Observations from R12**:  
- `load_dictionary` caused a `candidate_void` when attempted without prior `index_accounts` execution.  
- `account_index` was not in `available_outputs` at the time of the failed call.  

**Actionable Insight**:  
Always invoke `index_accounts` before `load_dictionary` when `dictionary_attached` is required. This avoids irreversible voiding of the candidate and ensures compliance with implicit dependencies.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment Protocol

**Supported Rule:**  
To achieve the `dictionary_attached` output required for the "Dictionary handoff" task, the `load_dictionary` tool **must be applied** after expanding the account group. This step is **necessary** for publication success, as observed in trajectory **R19**.

**Applicability:**  
- The `load_dictionary` tool is the **only** method to produce `dictionary_attached` (per tool descriptions).  
- In trajectory R19, the user failed to call `load_dictionary` after `expand_account`, leading to a publication rejection despite completing `expand_account` and `inspect` steps.  
- The `dictionary_attached` output was **missing** from available outputs at publication, confirming it was never generated.

**Unresolved Cases:**  
- No evidence confirms whether `load_dictionary` requires prerequisites (e.g., `account_expanded` or `account_index`). While trajectory R19 shows `expand_account` was completed before the failed publication, it is unclear if this is a prerequisite for `load_dictionary`.  
- Alternative explanations for failure (e.g., missing `account_index` or incomplete worksheet state) are **not ruled out** by the evidence.  

**Observations from R19:**  
- After `expand_account`, available outputs included `account_expanded` and `source_rows` but **not** `dictionary_attached`.  
- The `load_dictionary` tool was **never invoked**, and its absence directly correlates with the failed publication.  
- The task’s required output (`dictionary_attached`) was **never completed**, invalidating the publication attempt.  

**Conclusion:**  
The trajectory establishes that `load_dictionary` is **required** for `dictionary_attached`, but the dependency chain (e.g., whether `expand_account` or other steps are prerequisites) remains unresolved. Future tasks should prioritize invoking `load_dictionary` explicitly after account expansion.
</trajectory_skill>