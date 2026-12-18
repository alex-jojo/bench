<trajectory_skill id="R03">


### Provisional Skill:  
**"Expanding the store group directly produces the required 'store_expanded' output, enabling publication without needing additional expansions."**  

### Observations:  
- **Tested Possibility**: The trajectory confirms that expanding the store group (step 3) adds `store_expanded` to available outputs, which satisfies the work order's target. Publishing immediately after this step (step 4) is accepted, indicating that `store_expanded` alone meets the deliverable requirement.  
- **Evidence Rules Out**: Expanding other groups (e.g., account or period) is unnecessary for this specific task. The trajectory includes these steps, but their inclusion does not affect the success of the deliverable, suggesting they are optional or unrelated to the required output.  
- **Unresolved Cases**: If other outputs (e.g., `account_expanded`, `period_expanded`) were required, additional expansions might be needed. However, this instance only necessitates `store_expanded`, so the skill applies specifically to that scenario.  

### Applicability:  
This rule applies when the deliverable explicitly requires `store_expanded` and no other grouping expansions are needed. It does not generalize to cases requiring multiple expansions (e.g., for aggregated totals or cross-group analysis).  

### Citation:  
Trajectory **R03** demonstrates that expanding the store group directly achieves the required output, with publication succeeding on the fourth step. The evidence rules out the necessity of expanding other groups for this deliverable.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **"Aggregate store totals after mapping and dictionary loading"**

**Supported Rules:**  
1. **Prerequisite Order:**  
   - `load_dictionary` must precede `map_lines`, which must precede `aggregate` to produce `store_totals`.  
   - `store_totals` requires `mapped_rows` (from `map_lines`) and `dictionary_attached` (from `load_dictionary`).  

2. **Publication Trigger:**  
   - `publish` can be executed **only after** `store_totals` is generated, as confirmed by the terminal success in trajectory R07.  

**Applicability:**  
- Valid for work orders requiring `store_totals` as the deliverable, provided the starting stock includes `source_rows`, `account_expanded`, `period_expanded`, and `store_expanded`.  
- Assumes no missing prerequisites (e.g., `dictionary_attached` must already be available or generated via `load_dictionary`).  

**Unresolved Cases:**  
- **Alternative Paths:** If `mapped_rows` is already present (e.g., from prior steps), `map_lines` may be skipped, but this was not tested in the trajectory.  
- **Tool Reordering:** The sequence `load_dictionary → map_lines → aggregate` is optimal here, but other valid orders (e.g., `expand_*` tools first) might exist for different grouping requirements.  

**Evidence Rules Out:**  
- Using `aggregate` before `map_lines` would fail (missing `mapped_rows`).  
- Publishing without `store_totals` would result in a failed submission (as seen in failed episodes).  

**Caveat:**  
This skill is derived from trajectory R07 and assumes the presence of starting stock outputs. It does not generalize to cases where prerequisites are missing or deliverables differ.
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

<trajectory_skill id="R18">


### Provisional Skill: **Expand Store Group to Materialize Store Key**

**Supported Rules:**  
- **Rule 1:** If the required deliverable is `store_expanded`, the `expand_store` tool must be applied **before** publication.  
- **Rule 2:** Expanding account or period groups alone does not satisfy the requirement for `store_expanded`.  

**Applicability:**  
This rule applies to work orders requiring the `store_expanded` output, where the base worksheet includes `account_index` and `dictionary_attached` but lacks `store_expanded`. It is triggered when the trajectory includes missing outputs like `store_expanded` and a failed publication due to incomplete processing.  

**Unresolved Cases:**  
- **Untested Possibility:** Could additional steps (e.g., `map_lines` or `aggregate`) be required after `expand_store` in some scenarios?  
- **Evidence Rules Out:** Expanding `account` or `period` groups alone suffices for publication in this case, as demonstrated by the failed attempt to publish without `store_expanded`.  

**Citation:**  
Trajectory `R18` (step 4) shows that publication failed due to absence of `store_expanded`, while expanding `account` and `period` groups was insufficient. This establishes that `expand_store` is a necessary precursor to meeting the deliverable.  

**Note:** This skill is provisional and applies specifically to the observed conditions in this instance. Alternative explanations (e.g., missing prerequisites for `expand_store`) may exist in other contexts.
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