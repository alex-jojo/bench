<trajectory_skill id="R05">


### Provisional Skill: **Mapping Lines Requires Expanded Store and Indexed Accounts**

**Supported Rules:**  
1. **Dependency Chain:** To produce `mapped_rows`, the worksheet must first have `account_index` (from `index_accounts`) and `store_expanded` (from `expand_store`).  
   - Observed in trajectory R05: `index_accounts` (Step 1) and `expand_store` (Step 2) were executed before `map_lines` (Step 3), which generated `mapped_rows`.  
   - This sequence aligns with the tool descriptions: `map_lines` requires source data (e.g., `source_rows`, derived from `expand_store`).  

2. **Publication Trigger:** Once `mapped_rows` is created, `publish` can be applied directly without intermediate aggregation (`store_totals`) or expansion (`store_expanded`).  
   - Observed in trajectory R05: `mapped_rows` was available by Step 3, and `publish` succeeded immediately.  

**Untested Possibilities:**  
- Could `map_lines` work without `store_expanded`?  
  - **Not ruled out**, but trajectory R05’s success confirms that `expand_store` is sufficient for this task. Other workflows might require additional expansions (e.g., `expand_account` or `expand_period`), but this case does not necessitate them.  

**Evidence Rules Out:**  
- Applying `map_lines` before `index_accounts` or `expand_store` would fail (missing prerequisites).  
- Attempting to publish before `mapped_rows` is generated would result in an invalid submission (as seen in failed episodes where steps were reordered).  

**Alternative Explanations:**  
- The presence of `source_rows` in Step 2 (after `expand_store`) suggests that `expand_store` unlocks source data for mapping, but this is not explicitly stated in tool descriptions.  
- The success of `publish` without `aggregate` implies that `mapped_rows` alone meets the deliverable requirement, even if further aggregation could be optional.  

**Applicability:**  
Valid for tasks requiring `mapped_rows` as the final output, where `account_index` and `store_expanded` are prerequisites. Not universally applicable to all reporting workflows.  

**Citation:** Trajectory R05 (ID: R05) demonstrates the sequence and outcomes.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Reporting-line Assignment via Dictionary and Indexing  
**Supported Rule**: To achieve the target output `mapped_rows` for reporting-line detail, the sequence **`load_dictionary` → `index_accounts` → `map_lines`** is required, followed by `publish`. This sequence ensures prerequisites are met: the dictionary is attached, account indexes are built, and mappings are applied before final submission.  

**Applicability**: Valid when the target deliverable explicitly requires `mapped_rows` and the starting_stock includes `source_rows`, `account_expanded`, `period_expanded`, and `store_expanded`. The workflow assumes no missing prerequisites (e.g., `dictionary_attached` or `account_index` are not already present).  

**Unresolved Cases**:  
- **Alternative Order**: Could `index_accounts` be performed before `load_dictionary`? The evidence rules this out here, as `load_dictionary` was necessary to produce `dictionary_attached`, a prerequisite for `index_accounts` (implicit in the tool dependencies).  
- **Skipped Steps**: If `load_dictionary` is omitted, `index_accounts` would fail (no dictionary to link accounts). Similarly, omitting `index_accounts` would prevent `map_lines` from assigning reporting lines.  

**Citation**: Trajectory `R06` (success) confirms this sequence works. No conflicting trajectories are provided.  

**Caution**: This rule applies to this instance only. Other workflows might vary if starting_stock or tool availability differ.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Sequential Processing for Store Totals

**Supported Rule**:  
To produce `store_totals` for the deliverable "Deliver one signed total per period, store and reporting line," the following sequence is required:  
1. **Index accounts** (`index_accounts`) to create `account_index`.  
2. **Map lines** (`map_lines`) to generate `mapped_rows`.  
3. **Aggregate** (`aggregate`) using the mapped data to derive `store_totals`.  
4. **Publish** (`publish`) the final worksheet once all prerequisites are met.  

**Applicability**:  
This sequence is valid when the starting_stock includes `source_rows`, `dictionary_attached`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`). The `aggregate` tool depends on both `account_index` and `mapped_rows` being available.  

**Unresolved Cases**:  
- **Alternative Order**: If `map_lines` were performed before `index_accounts`, the `aggregate` step would fail due to missing `account_index`. This trajectory rules out such an order.  
- **Missing Prerequisites**: If any step’s output (e.g., `account_index`) is absent, `aggregate` cannot proceed, and publication fails.  

**Evidence**:  
Trajectory `R07` demonstrates success with this sequence, achieving the target in 4 calls. Deviating from this order (e.g., skipping `index_accounts`) would violate dependencies, as shown by the irreversible failure of invalid steps.  

**Caveat**:  
This rule applies to the specific context of this instance. Other workflows with different starting conditions or deliverables may require variations.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: **Expanding Account, Period, and Store Groups to Access Source Rows**

**Supported Rules:**  
1. **Expansion Sequence:** To access `source_rows` for publication, expand `account`, `period`, and `store` groups in sequence. This sequence is necessary to unlock the required output, as evidenced by trajectory R08.  
2. **Prerequisite Availability:** The starting_stock must include `account_index` and `dictionary_attached` to ensure the expanded groups can resolve the source rows.  
3. **Optimal Efficiency:** This approach achieves the deliverable in 4 calls (minimum total calls), as confirmed by the terminal outcome (`actual_calls` = `minimum_total_calls`).  

**Applicability:**  
- Valid when the target requires `source_rows` and the starting_stock includes `account_index` and `dictionary_attached`.  
- Assumes the source rows are nested within the expanded groups (not requiring `map_lines` or `aggregate`).  

**Unresolved Cases:**  
- **Alternative Paths:** If `source_rows` are not available after expansion, additional steps like `map_lines` or `load_dictionary` might be required.  
- **Dependency Conflicts:** If expanding a group is already voided by prior operations, this sequence could fail.  

**Cited Evidence:**  
- Trajectory R08: Expanding `account`, `period`, and `store` groups directly enabled `source_rows` availability, leading to successful publication.  
- Terminal feedback confirms `success_and_optimal` with `necessary_output_process_score` = 1.0.  

**Note:** This skill does not generalize to all scenarios. For example, if the deliverable required aggregated totals (`store_totals`), `aggregate` would be needed instead.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**"To produce `mapped_rows`, first expand the period (`expand_period`), index accounts (`index_accounts`), expand the store (`expand_store`), then map lines (`map_lines`). Publish once `mapped_rows` is available."**

---

### Observations & Applicability:  
1. **Established Dependencies**:  
   - The trajectory successfully generated `mapped_rows` after sequentially applying `expand_period`, `index_accounts`, `expand_store`, and `map_lines`.  
   - The starting_stock included `account_expanded` and `dictionary_attached`, eliminating the need for `expand_account` or `load_dictionary` in this case.  

2. **Ruled Out Alternatives**:  
   - The trajectory did **not** require `expand_account` or `load_dictionary`, as these outputs were already present in `starting_stock`. This rules out their necessity for this specific instance.  

3. **Unresolved Cases**:  
   - If `account_expanded` were absent, `expand_account` might be required. However, this scenario is untested here.  
   - The order of `expand_period` and `expand_store` could vary, but the observed sequence worked. Other permutations might also be valid.  

---

### Constraints:  
- **Applicability**: Valid only when `account_expanded` and `dictionary_attached` are already available in `starting_stock`.  
- **Work Unit Efficiency**: The sequence used 5 calls (minimum possible) and 3 work units, aligning with optimal resource usage.  
- **Publication**: Requires `mapped_rows` to be the sole unmet deliverable before invoking `publish`.  

**Cite**: Trajectory `R10` (success, 5 calls, 1.0 efficiency).
</trajectory_skill>