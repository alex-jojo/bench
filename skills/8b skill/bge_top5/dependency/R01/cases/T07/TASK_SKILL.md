<trajectory_skill id="R05">


### Provisional Skill: Reporting-Line Mapping Workflow  
**Supported Rules**:  
1. **Dictionary Attachment**: `load_dictionary` must be executed first to attach the account dictionary, ensuring mapping tools have access to account definitions.  
2. **Account Expansion**: `expand_account` is required to expose source rows (`source_rows`) needed for `map_lines`. This step is critical when `source_rows` are initially missing.  
3. **Mapping Dependency**: `map_lines` depends on both `account_index` (supplied in `starting_stock`) and `source_rows` (uncovered by `expand_account`).  
4. **Publication Timing**: `publish` can be executed immediately after `map_lines` if `mapped_rows` is the sole required output, avoiding unnecessary intermediate steps.  

**Applicability**:  
- Valid for workflows requiring `mapped_rows` as the final output, where `source_rows` are not preloaded.  
- Assumes `account_index` is already available in `starting_stock`.  

**Unresolved Cases**:  
- **Alternative Path**: Could `map_lines` be executed without `expand_account` if `source_rows` were already present? This remains untested.  
- **Order Flexibility**: Might `expand_period` or `expand_store` be substituted for `expand_account` in other contexts? The evidence does not rule this out.  

**Citations**:  
- Trajectory **R05** demonstrates success with `load_dictionary → expand_account → map_lines → publish`.  
- Observations confirm `source_rows` became available after `expand_account`, validating its necessity in this case.  

**Note**: This skill is context-specific to the "Reporting-line detail" task and does not generalize to all workflows.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Mapped Rows Generation via Indexing and Dictionary Attachment**

**Supported Rules:**  
1. **Dependency Chain for `mapped_rows`:**  
   - `index_accounts` (builds `account_index`) and `load_dictionary` (attaches `dictionary_attached`) are prerequisites for `map_lines`, which produces `mapped_rows`.  
   - These steps must precede `publish` to fulfill the target deliverable.  

2. **Optimal Call Sequence:**  
   - When the required output is `mapped_rows`, the minimal call sequence is:  
     `index_accounts` → `load_dictionary` → `map_lines` → `publish`.  
   - This sequence avoids unnecessary expansions (`expand_account`, etc.) if the target does not require grouped aggregation.  

**Applicability:**  
- Valid for work orders requiring `mapped_rows` as the deliverable, provided `source_rows` and `account_expanded` (or similar) are already available in `starting_stock`.  
- Assumes no prior `account_index` or `dictionary_attached` exists, as these are explicitly created in the trajectory.  

**Unresolved Cases:**  
- **Untested Possibility:** If `account_index` or `dictionary_attached` were already present, could `map_lines` be executed earlier?  
- **Evidence Rules Out:** Expansions (e.g., `expand_account`) are unnecessary here, as the trajectory succeeds without them. However, their absence may not generalize to all cases (e.g., if grouping is required for aggregation).  

**Caveat:**  
This skill is derived from a single successful trajectory (R06) and does not account for variations in `starting_stock` or deliverable requirements. Always verify prerequisites before applying.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill:  
**Sequence for Generating Store Totals**  
To produce `store_totals` for a work order requiring grouped totals (period, store, reporting line), the following steps are necessary in this order:  
1. **Load the account dictionary** (`load_dictionary`) to establish mapping references.  
2. **Map lines** (`map_lines`) to assign reporting lines to postings.  
3. **Aggregate** (`aggregate`) to compute totals using the mapped data.  
4. **Publish** (`publish`) the finalized worksheet.  

**Observations Establish:**  
- The trajectory confirms that this sequence (4 steps) achieves the required output (`store_totals`) with optimal efficiency (4 calls, no failures).  
- The dependency chain is validated: `load_dictionary` enables `map_lines`, which provides data for `aggregate`.  
- The terminal success (`publication_accepted`) rules out alternative sequences (e.g., aggregating before mapping).  

**Untested Possibilities:**  
- Could other tool orders (e.g., expanding groups before mapping) also work? The evidence does not address this.  
- Might `inspect` be required to verify prerequisites? This case did not need it, but other workflows might.  

**Alternative Explanations:**  
- The success here does not preclude scenarios where additional steps (e.g., `expand_account`) are required for different deliverables.  
- The absence of `dictionary_attached` in starting_stock necessitated `load_dictionary`, but workflows with pre-attached dictionaries might skip it.  

**Applicability:**  
This skill applies to work orders requiring `store_totals` as the final output, provided the starting_stock includes `source_rows`, `account_index`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: **Expanding Key Groups Before Publication**

**Supported Rule**:  
When the required deliverable is `source_rows`, expanding the `period`, `store`, and `account` groups in sequence is necessary to unlock the output. This is inferred from trajectory **R08**, where expanding these groups sequentially (steps 1–3) enabled `source_rows` to appear in `available_outputs`, allowing successful publication (step 4).  

**Observations**:  
- **Expansion dependency**: The initial `starting_stock` included `account_index` and `dictionary_attached`, but `source_rows` was absent until `account_expanded` (step 3) was completed.  
- **Publication trigger**: After expanding all three groups, `source_rows` became available, enabling the `publish` step to succeed (terminal `task_success` = true).  
- **Tool efficiency**: The trajectory used 4 calls (minimum possible) and avoided redundant steps like `map_lines` or `aggregate`, which were not required for this deliverable.  

**Untested Possibilities**:  
- Could alternative group expansions (e.g., `period_expanded` first) still work? The evidence does not rule this out, as the order of expansions might vary without affecting the outcome.  
- Could `map_lines` or `load_dictionary` be omitted in other cases? This trajectory did not require them, but their absence depends on pre-existing outputs like `dictionary_attached` in `starting_stock`.  

**Evidence Rules Out**:  
- Skipping any of the three expansions (`period`, `store`, `account`) would prevent `source_rows` from appearing, as shown by the trajectory’s dependency chain.  
- Using `publish` before `source_rows` is available would fail, as observed in the terminal `task_success` requirement.  

**Applicability**:  
This rule applies when the deliverable is `source_rows` and the starting stock includes `account_index`/`dictionary_attached`. It does not generalize to all deliverables (e.g., `store_totals` require `aggregate`).  

**Unresolved Cases**:  
- Whether the order of expansions (e.g., `store` before `period`) affects success.  
- Whether `source_rows` can be generated without expanding all three groups in some configurations.  

**Citation**: Trajectory **R08** (synthetic, `actual_configurable_CPU_backend_reference_execution`) confirms the necessity of expanding `period`, `store`, and `account` groups for `source_rows` publication.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**"After loading the dictionary, expand store and account groups, map lines, and aggregate, publish the worksheet if store_totals are available."**  

#### **Observations:**  
1. **Supported Rule:**  
   - Loading the dictionary (`load_dictionary`) and expanding `store_expanded` and `account_expanded` groups are prerequisites for mapping lines (`map_lines`) and aggregation (`aggregate`).  
   - The trajectory demonstrates that these steps generate `mapped_rows` and `store_totals`, which are critical for publication.  
   - **Publication requires `store_totals`**, as it was the final output available before the rejected submission.  

2. **Untested Possibility:**  
   - The target explicitly requests "one original posting per row" (implying `mapped_rows`), but the trajectory published `store_totals` instead. This suggests a potential mismatch between the deliverable and the final output.  

3. **Evidence Rules Out:**  
   - The trajectory’s failed publication confirms that **`store_totals` alone is insufficient** to meet the target, as the required output (`source_rows` or `mapped_rows`) was not explicitly validated.  
   - **`source_rows`** was available early (step 3), but the workflow bypassed it, indicating it may not be a required intermediate step.  

#### **Alternative Explanations:**  
- The target may require **both `mapped_rows` and `store_totals`**, but the trajectory prioritized aggregation.  
- The rejection could stem from missing `period_expanded` (initially present in starting stock) or unprocessed legal operations.  

#### **Applicability:**  
This skill applies when the deliverable requires aggregated totals (`store_totals`) and the workflow includes `load_dictionary`, `expand_store`, `expand_account`, `map_lines`, and `aggregate`. However, **it cannot guarantee success** in all cases due to unresolved ambiguities in output requirements.  

#### **Citation:**  
Trajectory **R20** (step 6: `publish` rejected) highlights the need to align final outputs with the target’s explicit requirements.
</trajectory_skill>