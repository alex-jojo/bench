<trajectory_skill id="R02">


### Provisional Skill: Direct Store Expansion for Handoff

**Supported Rule:**  
If the required output is `store_expanded` and the worksheet already contains `base_worksheet` and `account_index`, expand the store group directly after inspection, then publish. This bypasses intermediate steps like period expansion or mapping, as the required grouping is already materialized through `store_expanded`.

**Applicability:**  
Valid in cases where the target deliverable explicitly requires `store_expanded` and no additional grouping (e.g., period or account) is needed. The example trajectory (R02) confirms this path works when `store_expanded` is achievable without dependent operations like `map_lines` or `aggregate`.

**Unresolved Cases:**  
- **Untested Possibility:** If the worksheet lacks `account_index`, expanding the store might fail due to missing prerequisites.  
- **Evidence Rules Out:** The trajectory shows `account_index` was present, so no need for `index_accounts` or `load_dictionary` in this case.  

**Alternative Explanations:**  
- The order of expanding `period_expanded` before `store_expanded` might not affect success but was included in the tool order.  
- The absence of `mapped_rows` or `store_totals` suggests the deliverable does not require aggregation or mapping, aligning with the direct expansion approach.  

**Caveat:** This rule is provisional and applies only to scenarios matching the observed conditions. A single example cannot confirm universal validity.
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

<trajectory_skill id="R11">


### Provisional Skill: Expand Store Requires Mapped Rows

**Supported Rules:**  
- **Expand Store Prerequisite:** The `expand_store` operation requires the presence of `mapped_rows` before it can be applied.  
- **Order Dependency:** The `map_lines` tool must be executed prior to `expand_store` to ensure `mapped_rows` are available.  
- **Void Risk:** Attempting `expand_store` without `mapped_rows` results in a candidate void, terminating the task.  

**Applicability:**  
This rule applies to workflows requiring `store_expanded` as the final output. It is critical in scenarios where the base worksheet contains unprocessed source data (`source_rows`) that must be mapped to reporting lines (`mapped_rows`) before expanding store groups.  

**Unresolved Cases:**  
- **Alternative Path:** Could `expand_store` be valid if `source_rows` are directly accessible from the base worksheet? The evidence does not confirm this, as `source_rows` were initially missing.  
- **Tool Order Flexibility:** Could `expand_account` or `expand_period` precede `expand_store` without requiring `mapped_rows`? The trajectory’s failure suggests this is not permissible.  

**Citations:**  
- Trajectory ID `R11` demonstrates that `expand_store` failed when `mapped_rows` were absent, voiding the candidate.  
- The `map_lines` tool’s output (`mapped_rows`) is explicitly listed as initially missing, confirming its necessity.  

**Note:** This skill does not establish a universal rule but reflects observed dependencies in this instance. Other workflows may require additional prerequisites.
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