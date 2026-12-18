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

<trajectory_skill id="R08">


### Provisional Skill:  
**Expanding account, store, and period groups is necessary to generate the required source_rows output, enabling publication.**  

#### **Supported Rules**  
1. **Dependency Chain**:  
   - Expanding `account_expanded`, `store_expanded`, and `period_expanded` groups (via `expand_account`, `expand_store`, `expand_period`) is required to unlock `source_rows` as an available output.  
   - This sequence ensures the worksheet meets the deliverable criteria for "one original posting per row with period, store, source account, and signed amount."  

2. **Order Flexibility**:  
   - While the trajectory used the order `expand_account → expand_store → expand_period`, the public task context allows reordering of independent operations. Thus, any permutation of these three expansions may suffice.  

3. **Publication Trigger**:  
   - Once `source_rows` is available (after the three expansions), `publish` can be applied directly without requiring intermediate steps like `map_lines` or `aggregate`.  

#### **Unresolved Cases**  
- **Alternative Paths**:  
  - The trajectory does not test whether omitting one expansion (e.g., skipping `expand_period`) would still yield `source_rows`. The evidence rules out this possibility, as `source_rows` only becomes available after all three expansions.  
- **Tool Redundancy**:  
  - The absence of `map_lines` or `index_accounts` in the successful trajectory suggests these tools are not required for this specific deliverable, though their necessity in other configurations remains untested.  

#### **Observations**  
- **Trajectory R08** confirms that the three expansions, in any order, produce `source_rows` and enable publication.  
- **Publication Success**: The terminal outcome (`task_success: true`, `correct_submission: true`) validates the efficacy of this approach.  

#### **Caveats**  
- This skill applies only to cases where `source_rows` is the required deliverable and the starting stock includes `account_index` and `dictionary_attached`.  
- Other workflows (e.g., requiring `mapped_rows` or `store_totals`) may necessitate additional steps.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**"To achieve the required output `mapped_rows` for a reporting-line detail task, expand the store (`expand_store`), load the dictionary (`load_dictionary`), expand the period (`expand_period`), then apply `map_lines` followed by `publish`. This sequence is validated by trajectory R10, where these steps produced the necessary output without voiding the candidate."**

---

### Observations & Rationale:  
1. **Supported Rules**:  
   - The trajectory R10 successfully achieved `mapped_rows` by first expanding the store (`expand_store`), then loading the dictionary (`load_dictionary`), expanding the period (`expand_period`), and applying `map_lines`. This sequence aligns with the tool dependencies for mapping: dictionary attachment and group expansions are prerequisites for `map_lines`.  
   - The final `publish` step was accepted, confirming the worksheet met the deliverable.  

2. **Untested Possibilities**:  
   - Alternative sequences (e.g., expanding the account group instead of the store) are not ruled out but were not required in this case. The evidence does not confirm or deny their necessity for other configurations.  
   - The order of `expand_period` and `expand_store` could theoretically vary, but the trajectory’s success does not validate all permutations.  

3. **Unresolved Cases**:  
   - The trajectory does not explicitly test whether `expand_account` or `aggregate` are required for other deliverables (e.g., `store_totals`). These tools were not used here but might be necessary in different scenarios.  
   - The role of `index_accounts` remains unexplored in this context, though it was present in the starting stock.  

---

### Notes:  
- This skill applies specifically to the "reporting-line detail" task with the given toolset and starting conditions.  
- The example does not establish universal rules (e.g., "always expand the store first"), as other workflows might differ.  
- The trajectory’s success confirms the validity of the stated sequence but does not preclude alternative valid paths.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**When the target is to produce `mapped_rows`, prioritize `map_lines` over `aggregate` after ensuring `dictionary_attached` is available.**  

---

### Observations & Rulings:  
1. **Required Output**: The task demands `mapped_rows` (assigning reporting lines to source accounts).  
   - `map_lines` directly produces this output, making it the critical step.  
   - `aggregate` generates `store_totals`, which is unrelated to the target deliverable.  

2. **Prerequisites**:  
   - `dictionary_attached` must be loaded before `map_lines` (confirmed in step 2).  
   - `source_rows` and `account_index` (from starting_stock) are prerequisites for `map_lines`.  

3. **Failed Attempt**:  
   - Calling `aggregate` (step 4) voided the candidate, proving it is unnecessary here.  
   - This rules out `aggregate` as a valid step for this task.  

4. **Unresolved Cases**:  
   - The trajectory did not attempt `map_lines` before `aggregate`, leaving uncertainty about whether `map_lines` could have succeeded.  
   - Alternative paths (e.g., `map_lines` followed by `publish`) remain untested but are plausible.  

---

### Applicability & Constraints:  
- **Applies to**: Work orders requiring `mapped_rows` as the deliverable.  
- **Excludes**: Scenarios where `store_totals` or other aggregation is explicitly needed.  
- **Unresolved**: Whether `map_lines` alone suffices without additional steps (e.g., `expand_*` tools).  

---

### Citation:  
Trajectory **R17** demonstrates that `aggregate` is invalid for this task, while `map_lines` is essential. The failure of `aggregate` confirms its exclusion, but the absence of `map_lines` in the trajectory leaves alternative explanations open.
</trajectory_skill>