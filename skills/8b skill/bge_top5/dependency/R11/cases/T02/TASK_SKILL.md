<trajectory_skill id="R01">


### Provisional Skill:  
**"When the required deliverable is `account_expanded`, expanding the account group (`expand_account`) directly satisfies the target, enabling publication without additional processing steps."**  

---

### Observations Established:  
1. **Sufficiency of `expand_account`**: The trajectory demonstrates that performing `expand_account` alone produces the required output `account_expanded`, which meets the work order's goal of materializing source account codes. This aligns with the terminal success (`task_success`: `true`) and the acceptance of the publication.  
2. **Irrelevance of Other Tools**: The trajectory skips tools like `load_dictionary`, `map_lines`, or `index_accounts`, which are typically part of the tool order. This suggests these steps are **not mandatory** for this specific deliverable, though their absence does not confirm they are universally unnecessary.  
3. **Publication Efficiency**: Publishing immediately after `expand_account` (step 4) was accepted, indicating that the worksheet met the deliverable requirements without needing intermediate aggregation or mapping steps.  

---

### Distinguished Possibilities:  
- **Untested Possibility**: Other workflows involving `load_dictionary` or `map_lines` might be required in different contexts (e.g., if the deliverable demanded mapped reporting lines or dictionary linkage).  
- **Evidence-Ruled-Out**: In this instance, the deliverable was achieved without these steps, so their inclusion is **not required** for the specific case of `account_expanded`.  

---

### Applicability and Limitations:  
- **Applicable When**: The deliverable explicitly requires `account_expanded` and no additional processing (e.g., mapping, aggregation) is needed.  
- **Unresolved Cases**: Scenarios requiring downstream steps (e.g., `aggregate`, `map_lines`) for the deliverable would necessitate alternative workflows. This skill does not generalize to such cases.  

**Cited Trajectory**: `R01` (success via `expand_account` + `publish` without intermediate steps).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting-Line Assignment Workflow

**Supported Rules:**  
1. **Dictionary Attachment First:** `load_dictionary` must precede `index_accounts` to establish the account mapping framework (observed in trajectory R06, step 1).  
2. **Indexing Before Mapping:** `index_accounts` is required before `map_lines` to link source accounts to reporting lines (trajectory R06, step 2 → step 3).  
3. **Publish When Mapped Rows Exist:** `publish` can be executed once `mapped_rows` is generated, as confirmed by the accepted publication in trajectory R06 (step 4).  

**Applicability:**  
These rules apply when the deliverable requires assigning reporting lines to source accounts, and the starting_stock includes `source_rows`, `account_expanded`, and other expanded groups.  

**Unresolved Cases:**  
- **Alternative Order of Expansions:** The trajectory did not test reordering `expand_account`, `expand_period`, or `expand_store`, which may or may not be required depending on data structure.  
- **Skipped Indexing:** If `index_accounts` is omitted, `map_lines` would fail (as it depends on the account index), but this was not tested here.  

**Caveats:**  
- This sequence succeeded in R06 but does not guarantee universal validity. For example, workflows requiring aggregation (`store_totals`) or dictionary detachment might differ.  
- The success of `publish` depends on `mapped_rows` being the sole required output, which may not hold in all deliverables.  

**Trajectory Reference:**  
- **R06** confirms the validity of `load_dictionary → index_accounts → map_lines → publish` for reporting-line assignment.  
- No evidence rules out alternative paths, but this sequence is optimal for the given deliverable.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: Dictionary Attachment for Batch Handoff  
**Rule**: When the required output is `dictionary_attached` and the worksheet lacks it, use `load_dictionary` to attach the account dictionary.  
**Applicability**: Valid when the target deliverable explicitly requires `dictionary_attached` (e.g., "Dictionary handoff" work orders) and the starting_stock does not include it.  
**Observations**:  
- Trajectory R09 shows `load_dictionary` directly produces `dictionary_attached`, which matches the required output.  
- The step reward increases by 1 after `load_dictionary`, confirming its correctness.  
- Publication succeeds after this step, validating the output meets the deliverable.  

**Unresolved Cases**:  
- If the required output were not `dictionary_attached`, this rule would not apply.  
- If `load_dictionary` were already performed or prerequisites missing, this action would fail (as per tool constraints).  

**Caveat**: This rule is specific to the "Dictionary handoff" task type. Other workflows may require different tools for `dictionary_attached` (e.g., if the dictionary is pre-attached).
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Account Index Creation Dependency Chain

**Supported Rule:**  
To produce the required `account_index`, the sequence **expand_store → expand_period → load_dictionary → map_lines → index_accounts** must be executed in order. Skipping any step in this chain risks voiding the candidate, as demonstrated in trajectory R12.

**Applicability:**  
This rule applies when the deliverable requires mapping source accounts to supplier keys, and the worksheet contains `base_worksheet` and `account_expanded` as starting outputs. The prerequisites for `index_accounts` include `source_rows` (generated via `expand_period`), `dictionary_attached` (via `load_dictionary`), and `mapped_rows` (via `map_lines`). 

**Unresolved Cases:**  
- The trajectory R12 failed at `index_accounts` due to missing `dictionary_attached` and `mapped_rows`, but the observation incorrectly listed `source_rows` as available after `expand_period`. This suggests ambiguity in how `source_rows` is generated (possibly via an unmodeled dependency).  
- The tool `load_dictionary` and `map_lines` were not executed in R12, leaving alternative explanations for why `index_accounts` failed (e.g., incomplete prerequisites, tool-specific constraints).  

**Citation:**  
Trajectory R12 (step 4) voided the candidate when `index_accounts` was applied without `dictionary_attached` and `mapped_rows`, confirming that these steps are prerequisites. The failure rules out the possibility of skipping them.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Avoid Redundant Dictionary Load When Already Attached

**Supported Rules:**  
1. **Check for Existing Outputs:** If `dictionary_attached` is already present in `starting_stock` or `available_outputs`, skip calling `load_dictionary` to prevent redundant operations that may void the candidate.  
2. **Order of Operations:** Expand account groups (`expand_account`) before mapping lines (`map_lines`) to ensure proper data linkage.  
3. **Critical Path for Publication:** To meet the deliverable `source_rows`, `map_lines` must be executed before `aggregate` or `publish`.  

**Applicability:**  
- **Rules 1 and 2** apply when `dictionary_attached` is preloaded (as in `starting_stock`) and when expanding groups is required for mapping.  
- **Rule 3** is necessary for workflows requiring `source_rows` as the final output.  

**Unresolved Cases:**  
- **Trajectory R14** failed due to redundant `load_dictionary` (step 4), which was unnecessary since `dictionary_attached` was already in `starting_stock`. This highlights that **redundant operations can void the candidate**, but **no rule explicitly states** that all preloaded outputs must be checked before tool calls.  
- **Alternative Explanation:** The failure might also stem from omitting `map_lines` and `aggregate`, which are critical for generating `source_rows` and `store_totals`.  

**Citations:**  
- Trajectory ID `R14` (step 4): `load_dictionary` caused a `candidate_void` when `dictionary_attached` was already available.  
- `starting_stock` includes `dictionary_attached`, establishing its pre-existence.  

**Note:** A single example (R14) cannot confirm a universal rule, but it underscores the risk of redundant operations and the necessity of critical steps like `map_lines` for deliverables.
</trajectory_skill>