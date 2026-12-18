<trajectory_skill id="R04">


### Provisional Skill: Direct Index Generation with Pre-Attached Dictionary

**Supported Rule:**  
If the `dictionary_attached` output is already present and the `base_worksheet` is available, the `index_accounts` tool can be applied directly to produce the required `account_index` output. This eliminates the need for intermediate expansions (e.g., `expand_account`, `expand_period`, etc.) or mapping steps (e.g., `map_lines`) in this specific configuration.

**Applicability:**  
This rule applies **only** when:  
1. The `dictionary_attached` output is in the `starting_stock` (or generated via `load_dictionary`).  
2. The `base_worksheet` is present as the foundational input.  
3. The deliverable explicitly requires the `account_index` output (e.g., "batch index linking source accounts to supplier record keys").  

**Unresolved Cases:**  
- **Alternative Paths:** If the `dictionary_attached` is not pre-attached, `load_dictionary` would be required first, adding an extra step.  
- **Complex Groupings:** If the deliverable required aggregated totals (`store_totals`) or expanded groups (`store_expanded`), additional tools like `aggregate` or `expand_store` would be necessary.  
- **Mapping Dependencies:** If the deliverable required `mapped_rows` (e.g., linking postings to reporting lines), `map_lines` would need to precede `index_accounts`.  

**Evidence-Based Exclusions:**  
- The trajectory **rules out** the need for `expand_*` tools or `map_lines` in this case, as the `account_index` was directly generated without them.  
- The `inspect` step was used twice to confirm the presence of `account_index` before publication, establishing that the output was valid and complete.  

**Caveat:**  
This rule is **not generalizable** to all scenarios. For example, if the `dictionary_attached` were missing or the deliverable required additional processing (e.g., aggregation or expansion), the workflow would differ.  

**Trajectory Reference:**  
- **ID:** R04  
- **Observation:** The `index_accounts` tool produced the required `account_index` output in a single step, validated by the terminal `task_success` and `publication_accepted` status.
</trajectory_skill>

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

<trajectory_skill id="R19">


### Provisional Skill: Account Index Creation Dependency

**Supported Rule:**  
To deliver the `account_index` output, the sequence must include:  
1. Expanding required groups (`expand_store`, `expand_account`, `expand_period`) to unlock source data.  
2. Building the batch index via `index_accounts` before publication.  
3. Validating available outputs via `inspect` to confirm prerequisites are met.  

**Applicability:**  
This rule applies when the target deliverable is `account_index` and the starting_stock includes `base_worksheet`, `account_expanded`, and `period_expanded`. It assumes the supplier’s batch is already present and unaltered.  

**Unresolved Cases:**  
- **Alternative Path:** If `account_expanded` is already available (as in this case), `expand_account` might be redundant. However, the trajectory’s failure suggests it is required to unlock `source_rows` for indexing.  
- **Order of Operations:** The trajectory’s premature `publish` (before `index_accounts`) caused rejection. This rules out `publish` as a valid step unless `account_index` is already present.  

**Evidence:**  
- Trajectory R19’s `publish` failed due to missing `account_index`, confirming that `index_accounts` is mandatory.  
- The `expand_store` step added `store_expanded`, but without `index_accounts`, the index could not be built.  

**Caveats:**  
- This rule does not generalize to deliverables requiring `mapped_rows` or `store_totals`, which depend on different tools (`map_lines`, `aggregate`).  
- A single failure (e.g., R19) cannot confirm an "always" rule; other trajectories might succeed with omitted steps.
</trajectory_skill>