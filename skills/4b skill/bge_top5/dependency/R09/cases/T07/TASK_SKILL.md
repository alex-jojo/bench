<trajectory_skill id="R05">


**Provisional Skill:**  
The trajectory establishes that loading the dictionary (`load_dictionary`), expanding the account (`expand_account`), and mapping lines (`map_lines`) are sufficient to produce the required output `mapped_rows` for the "Reporting-line detail" work order. The successful publication (`publish`) confirms that the worksheet met the deliverable criteria.  

**Supported Rules:**  
1. **Dictionary Attachment is Required:** The `load_dictionary` tool must be applied first to link source accounts to supplier records, as evidenced by the trajectory’s initial step.  
2. **Account Expansion Enables Mapping:** The `expand_account` tool is necessary to unlock the account group, allowing `map_lines` to assign reporting lines to source accounts.  
3. **Publication Triggers Completion:** The `publish` tool is valid when `mapped_rows` is produced, as the terminal result shows a successful submission.  

**Un-tested Possibility:**  
Could `map_lines` function without explicitly expanding the account (`expand_account`)? The trajectory does not test this, as the account expansion was performed, but the success of the task does not rule out alternative pathways (e.g., pre-existing account data).  

**Alternative Explanation:**  
The success could hinge on the pre-existing `account_index` (from `index_accounts`), but the trajectory skips this tool, leaving its role unverified. The required output (`mapped_rows`) is achieved via `map_lines`, but the dependency on `account_expanded` (from `expand_account`) is explicitly confirmed by the observations.  

**Trajectory ID:** R05  
**Key Observations:**  
- `load_dictionary` and `expand_account` are critical for enabling `map_lines`.  
- The `publish` step is valid when `mapped_rows` is present, as confirmed by the terminal success.  
- No irreversible failures or voided candidates occurred, supporting the validity of the steps.
</trajectory_skill>

<trajectory_skill id="R07">


**Provisional Skill:**  
The trajectory establishes that loading the dictionary, mapping lines, and aggregating to produce `store_totals` is a valid path to meet the deliverable. The sequence of operations (`load_dictionary` → `map_lines` → `aggregate` → `publish`) is supported by the observations, as each step produces the required intermediate outputs (`dictionary_attached`, `mapped_rows`, `store_totals`) and culminates in a successful publication.  

**Rules Established:**  
- **Aggregation requires mapped rows**: The `aggregate` tool produces `store_totals` only after `mapped_rows` (from `map_lines`) are available. This is confirmed by the trajectory, where `aggregate` is applied only after `mapped_rows` are present.  
- **Dictionary loading is necessary**: The `dictionary_attached` output is explicitly required for the process, as it is part of the starting stock and must be loaded before `map_lines` can proceed.  

**Untested Possibility**:  
Could `store_totals` be generated without `map_lines` (e.g., directly from `source_rows`)? The trajectory does not test this, as `aggregate` was applied only after `map_lines`. However, the tool description specifies that `aggregate` replaces `mapped_rows` with `store_totals`, ruling out direct aggregation from `source_rows` as a valid path.  

**Ruled Out**:  
- Skipping `map_lines` before `aggregate` is invalid, as the tool requires `mapped_rows` as input.  
- Reusing unexpanded groups (`expand_account`, `expand_period`, `expand_store`) is not required here, as the starting stock already includes `account_expanded`, `period_expanded`, and `store_expanded`.  

**Alternative Explanations**:  
- The `dictionary_attached` might be redundant if `account_index` (from `index_accounts`) already provides necessary mappings, but the trajectory explicitly uses `load_dictionary`, suggesting it is a required step in this instance.  
- The order of `expand_account`, `expand_period`, or `expand_store` could vary, but these steps were not executed in the trajectory, leaving their applicability unresolved.  

**Trajectory ID**: R07  
**Observations**:  
- `dictionary_attached` and `mapped_rows` were generated via `load_dictionary` and `map_lines`.  
- `store_totals` was produced by `aggregate`, enabling successful `publish`.  
- All steps were completed within the allowed work units and calls.
</trajectory_skill>

<trajectory_skill id="R10">


**Provisional Skill:**  
The trajectory confirms that expanding the period group (`expand_period`), loading the account dictionary (`load_dictionary`), and expanding the account group (`expand_account`) are necessary prerequisites for successfully assigning reporting lines via `map_lines`. The sequence ensures the availability of `account_index` and `dictionary_attached`, enabling the production of `mapped_rows` and subsequent publication.  

**Observed Rules:**  
1. **Order of Operations:** `expand_period` must precede `load_dictionary` to ensure period context is available for mapping.  
2. **Dictionary Dependency:** `load_dictionary` is required for `map_lines` to function, as it provides the mapping schema.  
3. **Account Expansion:** `expand_account` is critical to unlock `account_expanded`, which is implicitly tied to the `account_index` for accurate line assignment.  

**Untested Possibilities:**  
- Could `map_lines` succeed without `expand_account` if `account_index` is already fully populated? The trajectory rules out this alternative, as `account_index` is part of the starting stock, not derived from expansion.  
- Could `publish` succeed without `mapped_rows`? The terminal success confirms `mapped_rows` is the sole required output, making this scenario invalid.  

**Unresolved Cases:**  
- If `load_dictionary` fails, `map_lines` would be void, but the trajectory assumes success.  
- Alternative paths (e.g., skipping `expand_period`) would void the candidate, as the trajectory’s success hinges on period and account expansion.  

**Alternative Explanations:**  
The success could also rely on `account_index` being pre-populated, but the trajectory’s steps explicitly use `load_dictionary` to attach the dictionary, ensuring alignment with the supplier’s batch. No other tool in the listed order (e.g., `aggregate`) is needed for this deliverable.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill:  
**"map_lines" requires "source_rows" to be present in available_outputs for successful execution.**  

---

### Observed Conditions:  
- The trajectory ended with a failure after attempting `map_lines`, which resulted in a "candidate_void" (irreversible failure).  
- At the time of the failure, `source_rows` was **not** in the available_outputs list (only `account_index`, `base_worksheet`, `dictionary_attached`, `period_expanded`, and `store_expanded` were present).  
- The required output `store_totals` was not generated, as `aggregate` was never called.  

---

### Distinguished Possibilities:  
- **Ruled Out**: The failure to execute `map_lines` is **not** due to a missing prerequisite beyond `source_rows`. The tool's description explicitly states it assigns reporting lines to "original postings," implying `source_rows` (original data) is a prerequisite.  
- **Untested**: Whether `source_rows` can be derived from `base_worksheet` via an unmentioned tool (e.g., a hidden mapping step) remains unexplored. The trajectory did not attempt to generate `source_rows` explicitly.  

---

### Alternative Explanations:  
- The failure could also stem from a misalignment between the tool's expected input and the worksheet's state, but the absence of `source_rows` in available_outputs directly rules out its presence.  
- The order might have required `aggregate` to be called first to generate `store_totals`, but the trajectory prioritized `map_lines` before this step, leading to an incomplete workflow.  

---

### Supported Rules:  
1. **Prerequisite Check**: `map_lines` cannot execute without `source_rows` in available_outputs.  
2. **Single-Use Processing**: Applying a tool (e.g., `map_lines`) after its prerequisites are unmet voids the candidate and ends the order.  
3. **Resource Constraints**: The failure occurred despite sufficient work units (7 initially, 5 remaining at failure), indicating the issue was not resource-related.  

---

### Unresolved Cases:  
- Whether `source_rows` can be generated from `base_worksheet` without explicit tooling (e.g., via a hidden `map_lines` or `aggregate` step).  
- The necessity of calling `aggregate` before `map_lines` to ensure `store_totals` is available for publication.  

---

### Trajectory ID: R15  
**Key Observation**: The failure to execute `map_lines` was directly tied to the absence of `source_rows`, confirming the tool's dependency on this output.
</trajectory_skill>

<trajectory_skill id="R16">


**Provisional Skill:**  
The trajectory establishes that the work order failed at the `map_lines` step, voiding the candidate and ending the order. The available outputs after step 3 (index_accounts) include `account_expanded`, `account_index`, `base_worksheet`, `period_expanded`, `source_rows`, and `store_expanded`, but `mapped_rows` was not produced. The required output `store_totals` remains unachieved, as the `aggregate` tool was never applied.  

**Tested Possibility:**  
The sequence `inspect → expand_account → index_accounts → map_lines` is ruled out as a valid path to completion, as `map_lines` caused an irreversible failure (candidate voided).  

**Untested Possibility:**  
An alternative order (e.g., `expand_period` before `expand_account` or using `load_dictionary` earlier) might resolve the mapping issue, but this remains unverified. The failure could also stem from missing prerequisites for `map_lines` (e.g., incomplete `source_rows` or `account_index`), though the worksheet included all required inputs at step 3.  

**Rules:**  
- Applying `map_lines` after `index_accounts` is invalid if `source_rows` or `account_index` are incomplete (though they were present here).  
- `publish` cannot occur until `store_totals` is produced, which requires `aggregate` to be applied after `mapped_rows`.  
- A failed `map_lines` voids the candidate, ending the order regardless of subsequent steps.  

**Observations:**  
- Trajectory ID: `R16` (step 4).  
- `map_lines` failed, leading to `candidate_voided` and `work_order_ended`.  
- `store_totals` was never generated, as `aggregate` was not called.
</trajectory_skill>