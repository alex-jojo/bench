<trajectory_skill id="R04">


### Provisional Skill: Dictionary Attachment for Batch Handoff  
**Supported Rule**: When the required output is `dictionary_attached` and the starting_stock includes `account_index`, the operation `load_dictionary` must be executed to fulfill the deliverable. This is confirmed by the trajectory where `load_dictionary` directly produced the required output, enabling successful publication.  

**Observations**:  
- The initial worksheet lacked `dictionary_attached`, but after `load_dictionary` (Step 2), it became available.  
- The terminal outcome validated the submission (`publication_accepted`) only after `dictionary_attached` was present.  
- Inspections (Steps 1 and 3) confirmed the state transitions, but no other operations (e.g., expansions, mappings) were needed for this specific task.  

**Untested Possibility**: Could `dictionary_attached` be achieved without `load_dictionary`?  
- **Evidence Rules Out**: The trajectory explicitly shows `load_dictionary` as the sole path to produce `dictionary_attached`. No alternative tool or step in the toolset achieves this output.  

**Alternative Explanations**:  
- If the required output were different (e.g., `store_totals`), other tools like `aggregate` or `expand_store` might be necessary.  
- The sequence of inspections and publication is critical to ensure the worksheet meets the deliverable criteria before submission.  

**Applicability**: This rule applies only to work orders requiring `dictionary_attached` as the deliverable, with `account_index` in starting_stock. Other cases may need different processing steps.
</trajectory_skill>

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

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment as a Mandatory Precondition for Publication

**Supported Rules:**  
1. **Load Dictionary Before Publishing:** The `load_dictionary` tool must be executed prior to `publish` to satisfy the required output `dictionary_attached`.  
   - *Applicability:* When the target deliverable explicitly requires `dictionary_attached` (e.g., "Dictionary handoff" work orders).  
   - *Evidence:* Trajectory R19 failed publication due to absence of `dictionary_attached`, despite completing `expand_account` and `inspect`.  

2. **Order of Operations:** Independent tools (e.g., `expand_account`, `index_accounts`, `map_lines`) can be reordered, but critical prerequisites like `load_dictionary` must precede `publish`.  
   - *Applicability:* For work orders requiring both data expansion and dictionary attachment.  
   - *Evidence:* Skipping `load_dictionary` in R19 invalidated the worksheet, even with partial expansions.  

**Unresolved Cases:**  
- **Alternative Pathways:** Could `dictionary_attached` be derived indirectly (e.g., via `index_accounts`)? The evidence rules this out, as `index_accounts` produces `account_index`, not `dictionary_attached`.  
- **Resource Constraints:** If work units are limited, is it permissible to skip `load_dictionary`? No, as it is a required output (`required_output": "dictionary_attached"`), and its absence invalidates the deliverable.  

**Caveats:**  
- A single trajectory (R19) does not establish an "always" rule, but it confirms that `load_dictionary` is critical for the observed target.  
- Other work orders may require additional steps (e.g., `map_lines`, `aggregate`) depending on deliverable specifics.  

**Citation:** Trajectory R19 (step 4) demonstrates that omitting `load_dictionary` leads to publication rejection, while the initial missing outputs list explicitly includes `dictionary_attached` as unmet.
</trajectory_skill>