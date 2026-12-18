<trajectory_skill id="R06">


### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rules**:  
1. **Dependency Order**: `index_accounts` → `load_dictionary` → `map_lines` → `publish` is required to produce `mapped_rows` for the deliverable.  
2. **Prerequisite Validation**: `account_index` and `dictionary_attached` must be generated before `map_lines` can assign reporting lines.  
3. **Final Step**: `publish` is valid only when `mapped_rows` is available and no prior steps void the candidate.  

**Observations**:  
- Trajectory R06 (synthetic) confirms that executing these steps in order achieves the target output (`mapped_rows`) with optimal efficiency (4 calls).  
- The sequence avoids voiding the candidate by ensuring no redundant operations (e.g., reapplying `index_accounts` after `map_lines`).  

**Untested Possibilities**:  
- Could alternative tools like `expand_*` groups interfere if not properly ordered?  
- Might `aggregate` or `inspect` be used to reduce calls in other contexts?  

**Evidence Rules Out**:  
- Using `map_lines` before `index_accounts` or `load_dictionary` would fail due to missing prerequisites.  
- Skipping `load_dictionary` would prevent dictionary attachment, invalidating `map_lines`.  

**Unresolved Cases**:  
- The trajectory does not test scenarios with missing `starting_stock` elements (e.g., `source_rows` absence).  
- No evidence addresses whether `expand_*` operations are mandatory for all work orders.  

**Applicability**: Valid for work orders requiring `mapped_rows` as the deliverable, provided `source_rows` and supplier batch are preloaded.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Group Expansion for Source Rows Availability

**Supported Rule**:  
When the required deliverable is `source_rows` and the starting_stock includes `account_index` and `dictionary_attached`, expanding the outermost groups (`expand_account`, `expand_period`, `expand_store`) in sequence will make `source_rows` available for publication. This approach achieves the target in 4 calls, avoiding unnecessary steps like `map_lines` or `aggregate`.

**Applicability**:  
This rule applies specifically to work orders where:  
1. `source_rows` is the required output.  
2. `account_index` and `dictionary_attached` are already present in starting_stock.  
3. The deliverable does not require mapping or aggregation (e.g., `source_rows` is directly accessible via group expansion).  

**Unresolved Cases**:  
- **Alternative Paths**: If `source_rows` is not available after group expansion (e.g., in a different trajectory), additional steps like `map_lines` or `load_dictionary` may be required.  
- **Group Dependencies**: The order of expansion (e.g., `expand_period` before `expand_account`) may vary based on nested group structures, which are not universally predictable.  

**Evidence**:  
- Trajectory **R08** demonstrates that expanding `account`, `period`, and `store` groups sequentially (steps 1–3) results in `source_rows` becoming available (step 3), enabling successful publication (step 4).  
- The terminal outcome confirms this path is optimal (`minimum_total_calls` = 4, `success_and_optimal` = true).  

**Caveat**:  
This rule is provisional and instance-specific. It does not establish an "always" rule, as other configurations (e.g., missing `account_index` or requiring mapping) would necessitate different processing steps.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**When the target output is `mapped_rows`, ensure `source_rows` are available by expanding the store (`expand_store`) before applying `map_lines`.**  

### Observations:  
- **Dependency Established**: The trajectory (R10) shows `source_rows` becomes available **only after** `expand_store` is executed. This directly enables `map_lines` to produce `mapped_rows`.  
- **Evidence Rules Out**: Other expansions (e.g., `expand_account`, `expand_period`) do not generate `source_rows`. The initial `starting_stock` lacks `source_rows`, confirming it is not pre-supplied.  
- **Unresolved Cases**: The necessity of `load_dictionary` or `index_accounts` for `map_lines` remains untested here, as the trajectory prioritizes store expansion for `source_rows`.  

### Applicability:  
This rule applies when `source_rows` are absent from `starting_stock` and `mapped_rows` is the required output. It assumes `expand_store` is the sole pathway to `source_rows` in this context.  

### Alternative Explanations:  
- If `source_rows` were pre-existing in `starting_stock`, this rule would not apply.  
- Other tools (e.g., `index_accounts`) might indirectly influence `map_lines`, but the trajectory does not confirm this.  

### Citation:  
Trajectory **R10** demonstrates that `expand_store` generates `source_rows`, enabling `map_lines` to complete the workflow.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Dictionary Attachment and Mapping Lines for Reporting-Line Assignment**

**Supported Rules:**  
1. **Load the dictionary** (`load_dictionary`) is a prerequisite for mapping operations, as it attaches the account dictionary to the workbook.  
2. **Map lines** (`map_lines`) must be executed **before** attempting aggregation (`aggregate`) to produce the required output `mapped_rows`.  
3. **Aggregate** is irrelevant for the deliverable `mapped_rows` and should not be used prematurely, as it requires `mapped_rows` as an input (which is not available until `map_lines` is completed).  

**Applicability:**  
- This skill applies to work orders requiring `mapped_rows` as the deliverable.  
- It assumes the starting stock includes `source_rows`, `account_index`, and `dictionary_attached` (via `load_dictionary`).  

**Unresolved Cases:**  
- The trajectory does not test whether `map_lines` is the only required step or if further operations (e.g., `expand_*` tools) are needed.  
- The failure of `aggregate` in the trajectory does not definitively rule out its use in other contexts (e.g., if `mapped_rows` were a prerequisite for aggregation).  

**Citations:**  
- **Trajectory R17** shows `load_dictionary` succeeds (step 2), but `aggregate` fails (step 4) due to missing prerequisites, ruling out premature aggregation.  
- The absence of `map_lines` in the trajectory’s steps highlights its necessity for producing `mapped_rows`, which is the target deliverable.  

**Alternative Explanations:**  
- The failure of `aggregate` could stem from missing inputs (e.g., `mapped_rows` not yet available) rather than the tool itself.  
- If `map_lines` were skipped, the deliverable `mapped_rows` would remain unproduced, necessitating its inclusion in the workflow.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Direct Publication of Source Rows After Group Expansion**

#### **Supported Rules**  
1. **Group Expansion Necessity**: Expanding the `account` and `store` groups is sufficient to unlock the `source_rows` output, which meets the deliverable requirement of "one original posting per row with period, store, source account, and signed amount."  
   - **Applicability**: When `source_rows` is listed as the required output and `period_expanded` is already in `starting_stock`, expanding `account` and `store` groups directly enables `source_rows` availability.  
   - **Evidence**: In trajectory `R20`, `source_rows` appeared in `available_outputs` after step 3 (expanding `store`). This suggests that `source_rows` is a derived output of the expanded groups, bypassing the need for intermediate steps like `map_lines` or `aggregate`.  

2. **Avoid Unnecessary Processing**: Steps such as `map_lines` and `aggregate` are not required if the deliverable (`source_rows`) is already available via group expansion.  
   - **Applicability**: If `source_rows` is present in `available_outputs` after group expansions, further processing (e.g., mapping or aggregation) is redundant and increases call count.  
   - **Evidence**: Trajectory `R20` included `map_lines` and `aggregate` before publication, which likely contributed to the rejected submission (`task_success`: false).  

3. **Publication Timing**: Publish immediately after unlocking the required output (`source_rows`) to minimize calls and avoid irreversible failures.  
   - **Applicability**: If `source_rows` is available and meets the deliverable criteria, publication should occur without additional processing.  
   - **Evidence**: Trajectory `R20` attempted publication after unnecessary steps, leading to a rejected submission. Direct publication after group expansion (step 3) would have been optimal.  

#### **Unresolved Cases**  
- **Alternative Explanation for `source_rows` Availability**: The appearance of `source_rows` after expanding `store` might depend on the interplay between `account_index` and `period_expanded`, which were already in `starting_stock`. Further testing is needed to confirm if all deliverables are satisfied by `source_rows` alone.  
- **Irreversible Failures**: While the trajectory did not encounter irreversible failures, the rejection of publication (`publication_rejected`) highlights that even non-fatal errors (e.g., missing outputs) can invalidate submissions.  

#### **Key Takeaway**  
This trajectory demonstrates that group expansions (`expand_account`, `expand_store`) can directly unlock the required output (`source_rows`), making subsequent steps like `map_lines` or `aggregate` unnecessary. The skill emphasizes prioritizing direct publication when deliverables are already available, avoiding redundant processing.
</trajectory_skill>