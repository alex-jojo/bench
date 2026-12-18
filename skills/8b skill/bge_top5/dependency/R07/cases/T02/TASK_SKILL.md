<trajectory_skill id="R02">


### Provisional Skill: Account Expansion for Required Output

**Supported Rule**:  
If the required output is `account_expanded`, expanding the account group directly produces it, enabling publication. This is valid when the worksheet already contains the base batch and dictionary, and no other grouping expansions are needed.  

**Applicability**:  
This rule applies in cases where the target deliverable explicitly requires `account_expanded` and the worksheet includes the prerequisite `base_worksheet` and `dictionary_attached`. The trajectory demonstrates that expanding the account group (step 3) directly satisfies the required output, making further expansions (e.g., `period_expanded`, `store_expanded`) unnecessary for this specific task.  

**Unresolved Cases**:  
- **Untested Possibility**: Expanding additional groups (e.g., period or store) might be required in other workflows if the deliverable depends on aggregated data (e.g., `store_totals`).  
- **Evidence Rules Out**: In this instance, the successful publication occurred without needing `aggregate`, `map_lines`, or other tools, indicating that the required output was achieved independently of these steps.  

**Observations**:  
- Trajectory `R02` confirms that `expand_account` produces `account_expanded` (step 3), which was sufficient for publication (step 4).  
- The terminal outcome (`task_success`: true) validates that the workflow met the deliverable requirements without unnecessary steps.  

**Note**: This skill is context-specific to the "Account handoff" task and does not generalize to all work orders. Alternative paths (e.g., using `map_lines` or `aggregate`) may exist but are not required here.
</trajectory_skill>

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

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment as a Critical Precondition for Publication

**Supported Rule:**  
To achieve the target deliverable ("dictionary_attached"), the `load_dictionary` tool must be applied **before** the `publish` tool. This step is necessary to satisfy the required output, as evidenced by the trajectory where `load_dictionary` directly produced the needed output and enabled successful publication.

**Applicability:**  
This rule applies when the work order explicitly requires the `dictionary_attached` output. It is valid in scenarios where the base worksheet already includes the supplier's batch and the required dictionary is not preloaded. However, it does not establish an absolute order for other operations (e.g., expansions like `expand_store` or `expand_account`), which may be optional depending on the deliverable's requirements.

**Unresolved Cases:**  
- **Alternative Order:** The trajectory loaded the dictionary early, but the evidence does not rule out loading it later (as long as before publication). For example, if other operations (e.g., `map_lines` or `aggregate`) were performed first, `load_dictionary` could still be valid.  
- **Dependency Conflicts:** If `load_dictionary` is applied after an irreversible operation (e.g., `expand_store`), the candidate might be voided. However, this was not observed in the trajectory.  

**Observations from Trajectory R09:**  
- The `load_dictionary` step directly produced the required `dictionary_attached` output, which was confirmed in the observation.  
- Publication succeeded only after `dictionary_attached` was available, validating its necessity.  
- Other steps (e.g., `expand_store`) were performed but did not affect the critical path to the deliverable.  

**Caveats:**  
This rule is provisional and derived from a single example. It cannot generalize to all cases (e.g., workflows requiring multiple dictionaries or different output dependencies). Always verify prerequisites for tools like `load_dictionary` before publication.
</trajectory_skill>