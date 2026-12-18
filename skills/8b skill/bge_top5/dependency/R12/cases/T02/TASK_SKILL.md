<trajectory_skill id="R04">


### Provisional Skill: Dictionary Attachment for Batch Handoff  
**Supported Rule**: When the required output is `dictionary_attached` and the starting_stock includes `base_worksheet` and `account_index`, the correct action is to call `load_dictionary` immediately, followed by `inspect` to confirm its availability, and then `publish` once the output is confirmed.  

**Applicability**: This rule applies specifically to work orders requiring a dictionary handoff (e.g., `ledger-r12-training-04`), where the supplier’s batch already includes `account_index` and the worksheet starts with `base_worksheet`. The sequence ensures the dictionary is attached without unnecessary steps.  

**Unresolved Cases**:  
- **Alternative Paths**: If the required output were not `dictionary_attached` (e.g., `store_totals`), this trajectory’s steps would be irrelevant.  
- **Missing Prerequisites**: If `account_index` were absent from starting_stock, `load_dictionary` might fail (though the tool’s description does not specify dependencies).  

**Observations**:  
- **Tested**: `load_dictionary` successfully produced `dictionary_attached` (Step 2, process_score 0.5).  
- **Ruled Out**: Tools like `expand_*` or `map_lines` were unnecessary here, as the deliverable did not require grouping or mapping.  
- **Efficiency**: The minimal call count (2 actual calls: `load_dictionary` + `publish`) aligns with the terminal `minimum_total_calls` of 2, confirming optimality.  

**Caveat**: This rule is derived from a single trajectory and cannot generalize to all scenarios. For example, workflows requiring intermediate expansions or aggregations would need additional steps.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rules**:  
1. **Dictionary Attachment**: `load_dictionary` must precede `map_lines` to enable account-to-reporting-line mapping.  
2. **Period Expansion**: `expand_period` is required to unlock source rows for mapping, as `source_rows` becomes available post-expansion.  
3. **Direct Mapping**: `map_lines` produces `mapped_rows` directly if `dictionary_attached` and `source_rows` are present.  
4. **Publishing Threshold**: `publish` can be executed immediately after `map_lines` if `mapped_rows` meets the deliverable requirement.  

**Applicability**:  
- Valid when `starting_stock` includes `base_worksheet`, `account_expanded`, and `store_expanded`.  
- Requires `source_rows` to be accessible via `expand_period` (or other expansions if `source_rows` is not preloaded).  

**Unresolved Cases**:  
- **Store Expansion Necessity**: The trajectory does not test whether `expand_store` is required if `store_expanded` is already in `starting_stock`. Evidence here rules out needing it for this specific deliverable.  
- **Alternative Expansions**: If `source_rows` were absent, expanding `account` or `period` might be required, but this case depends on preloaded data.  

**Citation**: Trajectory `R05` demonstrates success with `load_dictionary → expand_period → map_lines → publish`, confirming these steps as valid under the recorded conditions.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill:  
**Rule**: To produce `mapped_rows` for reporting-line detail, first execute `index_accounts` and `load_dictionary` to establish account linkage and dictionary context, then apply `map_lines`.  

**Applicability**:  
- **Required when**: The target output is `mapped_rows`, and the worksheet lacks `account_index` or `dictionary_attached` in the starting stock.  
- **Dependencies**: `index_accounts` and `load_dictionary` are prerequisites for `map_lines` to assign reporting lines.  
- **Termination**: Publish only after `mapped_rows` is generated, confirmed by `publication_accepted`.  

**Unresolved Cases**:  
- If `account_index` or `dictionary_attached` already exist, `index_accounts` or `load_dictionary` may be skipped, but this requires prior validation.  
- Alternative paths (e.g., using `expand_*` tools) might exist if grouping keys are pre-exposed, but this trajectory rules out such shortcuts for the given deliverable.  

**Citation**:  
- Trajectory `R06` (synthetic) demonstrates that `index_accounts` → `load_dictionary` → `map_lines` → `publish` achieves the target with 4 calls, validated by `task_success` and `publication_accepted`.  
- Evidence rules out omitting `index_accounts` or `load_dictionary`, as their absence would prevent `map_lines` from producing `mapped_rows`.  

**Limitation**:  
This sequence is optimal for the described case but does not generalize to all scenarios (e.g., workflows with pre-existing `account_index` or alternative mapping methods).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Store Totals Generation via Dictionary Mapping**

#### **Supported Rules**  
1. **Dictionary Attachment Requirement**: If `dictionary_attached` is not present in `starting_stock`, `load_dictionary` must be called first. This is necessary to link source accounts to supplier records, as evidenced by trajectory R07 (step 1).  
2. **Mapping Precedence**: `map_lines` must follow `load_dictionary` to assign reporting lines to postings. Trajectory R07 (steps 1–2) confirms this sequence, as `mapped_rows` becomes available after `map_lines`.  
3. **Aggregation Dependency**: `aggregate` requires `mapped_rows` and `store_expanded` (already in `starting_stock`) to produce `store_totals`. Trajectory R07 (step 3) validates this, as `store_totals` is generated after `map_lines`.  
4. **Publication Finality**: Once `store_totals` is available, `publish` must be called to submit the deliverable. Trajectory R07 (step 4) shows this step is irreversible and ends the order upon acceptance.  

#### **Applicability**  
This sequence applies when:  
- The target is **store_totals**.  
- `starting_stock` includes `account_expanded`, `period_expanded`, and `store_expanded` (as in R07).  
- `dictionary_attached` and `mapped_rows` are absent initially.  

#### **Unresolved Cases**  
- **Alternative Orders**: Could `expand_account`, `expand_period`, or `expand_store` be used instead of relying on pre-existing expanded groups? Trajectory R07 does not test this, so it remains untested.  
- **Prerequisite Omissions**: If `mapped_rows` is missing due to skipped `map_lines`, `aggregate` fails (as seen in R07’s initial missing outputs). This rules out skipping `map_lines` when `mapped_rows` is required.  

#### **Citations**  
- **Trajectory R07** confirms the sequence `load_dictionary → map_lines → aggregate → publish` achieves the target with optimal calls (4 steps).  
- **Observations** in steps 1–4 show irreversibility of processing and publication, validating the necessity of each step.  

#### **Limitations**  
This rule does not generalize to cases where `starting_stock` includes `dictionary_attached` or `mapped_rows` pre-emptively. A single example (R07) cannot establish an "always" rule.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Prerequisites  
**Rule:** The `load_dictionary` tool requires an active `account_index` to attach the dictionary successfully.  
**Applicability:** This rule applies when the worksheet lacks an `account_index` or if prior operations (e.g., `index_accounts`) are not completed before invoking `load_dictionary`.  
**Observations:**  
- In trajectory **R12**, `load_dictionary` failed with a `candidate_void` error despite `account_expanded` being available. This rules out the failure being due to missing `account_expanded`.  
- The absence of `account_index` (initially missing in starting_stock) likely caused the failure, as `index_accounts` was not executed in the trajectory.  
**Unresolved Cases:**  
- Alternative explanations include missing `source_rows` or incorrect tool ordering (e.g., expanding groups before indexing).  
- The failure does not confirm a universal "always" rule, as other trajectories might succeed with different prerequisites.  
**Citation:** Trajectory R12 (step 4) demonstrates that `load_dictionary` voids the candidate when prerequisites like `account_index` are unmet.
</trajectory_skill>