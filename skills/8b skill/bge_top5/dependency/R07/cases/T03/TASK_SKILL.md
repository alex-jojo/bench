<trajectory_skill id="R05">


### Provisional Skill:  
**Sequence of Operations for Generating Mapped Rows**  
To fulfill the deliverable "mapped_rows," the following steps are required in this instance:  
1. **Index Accounts** (`index_accounts`) to produce `account_index`, establishing a link between source accounts and supplier records.  
2. **Expand Store** (`expand_store`) to generate `store_expanded` and unlock `source_rows`, which are prerequisites for mapping.  
3. **Map Lines** (`map_lines`) to assign reporting lines to original postings, producing `mapped_rows`.  
4. **Publish** (`publish`) to submit the worksheet once `mapped_rows` is achieved.  

**Observations Establish:**  
- The sequence `index_accounts → expand_store → map_lines → publish` is optimal and necessary for this instance, as skipping any step (e.g., omitting `expand_store`) would leave missing prerequisites (e.g., `source_rows`).  
- The terminal success (`task_success: true`) confirms that this sequence meets the required output (`mapped_rows`) within the minimum call count (4).  

**Untested Possibility vs. Rules Out:**  
- **Untested:** Alternative sequences (e.g., expanding accounts/periods first) might work in other contexts, but this trajectory rules out such paths for this specific deliverable.  
- **Rules Out:** Skipping `index_accounts` or `expand_store` would fail due to missing prerequisites (e.g., `account_index` or `source_rows`), as evidenced by the irreversible failure consequences in the tool descriptions.  

**Reservations:**  
A single instance cannot confirm this sequence is universally optimal. For example, if `source_rows` were already available, `expand_store` might be unnecessary. However, the evidence here validates the sequence as necessary for the recorded conditions.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rule**: To fulfill a "mapped_rows" deliverable requiring reporting-line assignment, the sequence **load_dictionary → index_accounts → map_lines → publish** is valid and optimal. This sequence ensures prerequisite outputs (dictionary_attached, account_index) are available before mapping, enabling successful publication.  

**Applicability**:  
- **Required**: The starting_stock must include `source_rows`, and the worksheet must already contain `base_worksheet`, `account_expanded`, `period_expanded`, and `store_expanded`.  
- **Excludes**: Skipping `load_dictionary` or `index_accounts` would void the candidate (as observed in trajectory R06, where missing prerequisites trigger irreversible failure).  

**Unresolved Cases**:  
- **Alternative Orderings**: The evidence does not test whether `expand_*` operations (e.g., `expand_store`) could be reordered independently.  
- **Parallelism**: The trajectory assumes linear processing, but the interface allows reordering "independent legal operations" (e.g., expanding multiple groups concurrently).  

**Citation**: Trajectory R06 demonstrates success with this sequence, achieving the target output in 4 calls. No failed steps or voided candidates occurred, confirming the validity of this workflow under the recorded conditions.  

**Note**: This rule applies to the specific instance and does not generalize to all scenarios (e.g., workflows requiring aggregation or dictionary detachment).
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Unlocking Source Rows via Group Expansions

**Supported Rule**:  
When the required output is `source_rows`, expanding the outermost groups (`period`, `account`, `store`) in sequence (before publication) ensures the `source_rows` becomes available. This sequence unlocks the necessary data structure to meet the deliverable.

**Applicability**:  
Valid for cases where `source_rows` is a required output and the initial `starting_stock` includes `base_worksheet`, `account_index`, and `dictionary_attached`. The trajectory demonstrates that expanding `period`, `account`, and `store` groups directly enables `source_rows` without needing `map_lines` or `aggregate`.

**Unresolved Cases**:  
- **Alternative Explanation**: The `source_rows` might already exist in the `base_worksheet` but remain inaccessible until group expansions are applied. This is not explicitly confirmed by the tool descriptions.  
- **Edge Cases**: If `source_rows` requires mapping or aggregation (e.g., in other trajectories), this rule would not apply. The current example does not establish a universal dependency on group expansions for all scenarios.

**Cited Evidence**:  
Trajectory **R08** (synthetic) shows that expanding `period`, `account`, and `store` (steps 1–3) unlocks `source_rows` (step 3), enabling successful publication (step 4) with minimal calls. The evidence rules out the need for `map_lines` or `aggregate` in this case.  

**Reserve**:  
This rule is provisional and applies only to the observed conditions. Other workflows may require additional steps.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**Mapping Requires Expansion and Indexing**  
To generate `mapped_rows`, the worksheet must first expand account and store groups (`account_expanded`, `store_expanded`), create an account index (`account_index`), and then apply `map_lines`. This sequence is necessary when `mapped_rows` is not pre-existing.  

### Observations:  
- **Established**: The trajectory (R10) successfully produces `mapped_rows` via `map_lines` after `account_expanded`, `account_index`, and `store_expanded` are available.  
- **Untested Possibility**: Could `period_expanded` (already present in starting_stock) influence mapping? The evidence does not rule this out, as the trajectory did not use it.  
- **Ruled Out**: Expanding period or other groups is unnecessary here, as the deliverable was achieved without them.  

### Applicability:  
This rule applies when `mapped_rows` is required and the prerequisites (`account_expanded`, `account_index`, `store_expanded`) are missing. It does not apply if `mapped_rows` is already available or if alternative grouping expansions (e.g., period) are explicitly needed.  

### Unresolved Cases:  
- Whether `period_expanded` is a redundant or required step in other contexts.  
- If `account_index` can be bypassed in scenarios where account mappings are pre-defined.  

**Citation**: Trajectory R10 demonstrates the sequence’s validity, but alternative paths remain possible.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Group Expansion and Mapping for Source Postings**

**Supported Rules:**  
1. **Expand Account and Store Groups First:**  
   - Expand `account_expanded` and `store_expanded` to unlock access to `source_rows` (initially missing) and ensure grouping keys for aggregation.  
   - **Observation:** In trajectory R20, `source_rows` became available after `expand_store`, indicating that expanding store groups is critical for accessing the required source data.  

2. **Map Lines to Assign Reporting Details:**  
   - Use `map_lines` to link original postings to their period, store, source account, and signed amount.  
   - **Observation:** `mapped_rows` was produced after `map_lines`, aligning with the deliverable requirement to "assign a reporting line to each original posting."  

3. **Avoid Unnecessary Aggregation:**  
   - Aggregation (`store_totals`) is not required if the deliverable only needs individual postings (`source_rows` or `mapped_rows`).  
   - **Observation:** Trajectory R20 included `aggregate` but failed to publish successfully, suggesting that aggregation might have been redundant or misaligned with the target output.  

**Applicability:**  
This skill applies when the deliverable requires individual source postings with detailed metadata (period, store, account, amount) rather than aggregated totals. It assumes the starting stock includes `base_worksheet`, `period_expanded`, and `dictionary_attached`.  

**Unresolved Cases:**  
- **Ambiguity in Aggregation Necessity:** If the deliverable requires both individual postings and totals, `aggregate` may be needed. However, in this case, the publication failure suggests it was unnecessary.  
- **Order of Operations:** While `expand_account` and `expand_store` are critical, the exact sequence (e.g., `expand_account` before `expand_store`) may vary depending on data structure.  

**Citations:**  
- Trajectory R20: `expand_store` unlocked `source_rows`, and `map_lines` produced `mapped_rows` (step 3–4).  
- Terminal feedback: Publication failed despite completing `mapped_rows` and `store_totals`, indicating potential misalignment with the deliverable's requirements.  

**Alternative Explanations:**  
- The publication rejection might stem from missing prerequisites (e.g., unprocessed `account_index` or unexpanded `period_expanded`), though these were already addressed in the trajectory.  
- The target may implicitly require both `mapped_rows` and `store_totals`, necessitating `aggregate` despite the deliverable's phrasing.  

This skill prioritizes direct mapping of source data while avoiding superfluous steps, ensuring minimal calls and alignment with the deliverable's explicit requirements.
</trajectory_skill>