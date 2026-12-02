<trajectory_skill id="R01">


### Provisional Skill: Expand Store Group for Store Key Materialization

**Supported Rule:**  
If the required output is `store_expanded` (as in this task's target "Hand off the worksheet with the store key materialized on its records"), then **`expand_store`** is the necessary operation to produce this output. The trajectory confirms this:  
- **Observation R01-step2** shows `expand_store` successfully generated `store_expanded` in one call, meeting the deliverable.  
- **Publication in R01-step4** was accepted after `store_expanded` was available, confirming it satisfies the task.  

**Applicability:**  
This rule applies when the worksheet lacks `store_expanded` and no prior processing has voided the candidate. The task's `starting_stock` includes only `base_worksheet`, and `expand_store` is the first operation needed to unlock the store group.  

**Unresolved Cases:**  
- **Untested Possibility:** Could other operations (e.g., `expand_account` or `map_lines`) indirectly enable `store_expanded`? Not in this case, as the trajectory shows `expand_store` alone sufficed.  
- **Evidence-Ruled-Out Cases:** Operations like `aggregate` (which produces `store_totals`) or `map_lines` (which requires `source_rows`) were unnecessary here. The trajectory’s success depended solely on `expand_store`, and attempting other operations would have wasted calls or voided the candidate.  

**Alternative Explanations Preserved:**  
- If the worksheet had dependencies on `account_expanded` or `dictionary_attached`, this rule might not apply. However, the task’s `required_output` explicitly called for `store_expanded`, and the trajectory confirmed this path was valid.  

**Cited Trajectory:** R01 (steps 2–4).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Expand Account Group for Account Code Materialization

**Supported Rule**:  
When the required deliverable is `account_expanded` (materializing original source account codes), the `expand_account` tool must be applied. This is evidenced by trajectory **R02**, where `expand_account` was executed in step 3, producing `account_expanded` and enabling successful publication (step 4). The terminal outcome confirms that this output fulfilled the work order's target.

**Applicability**:  
- **Required Output**: If the work order specifies `account_expanded` as the target, `expand_account` is necessary.  
- **Prerequisites**: No prior steps (e.g., `expand_store` or `load_dictionary`) are strictly required for `expand_account`, as shown in R02 where `expand_store` was performed but not critical to achieving `account_expanded`.

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` be skipped if `account_expanded` already exists in the worksheet? The evidence does not rule this out, as the initial state in R02 lacked `account_expanded`, but the task assumes it was missing.  
- **Alternative Explanation**: The `expand_store` step in R02 might have been part of a broader workflow unrelated to the `account_expanded` target, though it did not interfere with success.

**Observations from R02**:  
- `expand_account` directly produced the required output `account_expanded`.  
- The `inspect` step (step 1) confirmed initial missing outputs, guiding the sequence of actions.  
- Publication succeeded only after `account_expanded` was available, aligning with the work order's requirements.  

**Conclusion**:  
This rule applies when the deliverable explicitly requires `account_expanded`. Other steps (e.g., `expand_store`) may be optional or context-dependent and should be evaluated based on the specific worksheet structure.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Work Order Completion

**Supported Rule**:  
When the required output is `period_expanded` and the initial missing outputs include `store_expanded`, `account_expanded`, and `period_expanded`, the correct sequence to complete the work order is to:  
1. Expand the store group (`expand_store`),  
2. Expand the account group (`expand_account`),  
3. Expand the period group (`expand_period`),  
4. Publish the worksheet (`publish`).  

**Applicability**:  
This sequence was successful in trajectory **R03**, where the work order required materializing the period key on records. The initial missing outputs included all three expansions (`store_expanded`, `account_expanded`, `period_expanded`), and completing them in order allowed publication.  

**Observations**:  
- Expanding `store`, `account`, and `period` groups sequentially added the required outputs to the worksheet.  
- Publishing succeeded only after all three expansions were completed, indicating that all were prerequisites for the deliverable.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Whether a different order of expansions (e.g., `account` → `store` → `period`) would also work.  
- **Ruled Out**: Expanding only the `period` group would not suffice, as the initial missing outputs included `store_expanded` and `account_expanded`, which were explicitly required for the deliverable.  

**Alternative Explanations**:  
The requirement to expand all three groups may stem from the worksheet's structure or dependencies not explicitly stated in the task description. This instance does not confirm whether these expansions are strictly necessary or if they are part of a broader process.  

**Cited Trajectory**:  
- **R03**: Steps 1–4 confirm the sequence and outcome.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: Generate Account Index for Handoff

**Supported Rule**:  
When the deliverable requires the `account_index` output, use the `index_accounts` tool directly. This produces the required output in one processing step, enabling publication once the index is available.

**Applicability**:  
- **Observed Conditions**: The `account_index` was generated by `index_accounts` in trajectory R04. Inspection confirmed its availability before publication.  
- **Dependencies**: No prior expansions (e.g., `expand_account`) or mappings (`map_lines`) were needed, as the supplier’s batch already included the base worksheet and dictionary.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `index_accounts` fail if the dictionary is incomplete? (Not ruled out here; no error was observed.)  
- **Alternative Explanations**: Other tools (e.g., `load_dictionary`) might indirectly support `index_accounts`, but this case did not require them.  

**Publication Requirement**:  
Publish only after `account_index` is confirmed in `available_outputs` via inspection.  

**Trajectory Evidence**:  
- R04: `index_accounts` → `account_index` → `publish` (success).  
- No redundant steps (e.g., expansions) were needed for this deliverable.  

**Note**: A single example does not confirm `index_accounts` is universally sufficient. Other tasks may require additional preprocessing.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Index Accounts and Expand Period Before Mapping Lines**

**Supported Rules & Observations**  
- **Prerequisite Sequence**:  
  To produce `mapped_rows` (required for the deliverable), the trajectory establishes that **`index_accounts`** (to link accounts to supplier records) and **`expand_period`** (to expose `source_rows`) must be completed first. This sequence was validated in trajectory **R05** (steps 1–3), where these actions enabled `map_lines` to succeed.  

- **Applicability**:  
  This rule applies when the worksheet lacks `account_index` or `source_rows` (as in R05’s initial state). Reusing pre-existing outputs (e.g., `account_expanded`, `dictionary_attached`) avoids redundant steps.  

- **Untested Possibilities**:  
  - Whether **`expand_account`** or **`expand_store`** could substitute for `expand_period` in other scenarios (not required here).  
  - Whether **`load_dictionary`** is always prerequisites for `index_accounts` (not explicitly tested in R05).  

- **Evidence-Ruled-Out Cases**:  
  - **Redundant expansions**: `expand_account`/`expand_store` were unnecessary here, as their outputs were already in `starting_stock`.  
  - **Skipping `index_accounts`**: Attempting `map_lines` without it would fail (as `account_index` is a prerequisite for mapping).  

**Unresolved Cases**  
- No evidence confirms if `expand_period` is universally required for `source_rows` (could depend on worksheet structure).  
- No data on whether `load_dictionary` affects `map_lines` outcomes.  

**Trajectory Reference**  
- **R05**: Steps 1–4 confirm the sequence `index_accounts` → `expand_period` → `map_lines` → `publish` achieves the deliverable with minimal calls.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: `map_lines` Dependency Chain for Reporting-Line Assignment

**Supported Rule:**  
To produce `mapped_rows` (required for publication in this task), the sequence **load_dictionary → index_accounts → map_lines** must be executed in order. This chain ensures the account dictionary is attached, source accounts are indexed, and original postings are mapped to reporting lines.  

**Applicability:**  
- **Observations from R06:**  
  - `load_dictionary` (step 1) attaches the dictionary, enabling `index_accounts` (step 2) to link source accounts to supplier keys.  
  - `map_lines` (step 3) depends on `account_index` (produced by step 2) to assign reporting lines to `source_rows` (from starting_stock).  
  - Publication succeeds only after `mapped_rows` is available.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:**  
  - Using `expand_account`/`expand_period` was unnecessary here because `account_expanded` and `period_expanded` were already in `starting_stock`.  
  - Directly calling `map_lines` without `load_dictionary` or `index_accounts` would fail (prerequisites missing).  
- **Untested:**  
  - Whether alternative orders (e.g., `index_accounts` before `load_dictionary`) could work if the dictionary were not required for indexing.  
  - If `source_rows` were missing, whether `expand_store` or other expansions would be needed.  

**Limitations:**  
This rule applies only when `account_expanded`, `period_expanded`, and `source_rows` are preloaded. If expansions were missing, `expand_store`/`expand_account` might be required first. Alternative workflows (e.g., using `aggregate` instead of `map_lines`) are not evaluated here.  

**Cited Trajectory:** R06 (task_success: true, steps: load_dictionary → index_accounts → map_lines → publish).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Index Accounts → Map Lines → Aggregate → Publish**

**Supported Rules & Applicability**  
- **Observations from Trajectory R07**:  
  - The required output `store_totals` depends on completing `index_accounts` (to link accounts), `map_lines` (to assign reporting lines), and `aggregate` (to compute totals).  
  - The sequence `index_accounts → map_lines → aggregate → publish` achieved the deliverable with minimal calls (4/4 optimal).  
  - Intermediate outputs (`account_index`, `mapped_rows`, `store_totals`) were explicitly required for progression.  

**Unresolved Cases**  
- **Untested Possibilities**: Alternative orders (e.g., reordering expansions or using `inspect` earlier) are not ruled out by this trajectory.  
- **Evidence-Ruled-Out Cases**:  
  - Skipping `index_accounts` or `map_lines` would leave prerequisites unmet for `aggregate` (as seen in initial `missing_outputs`).  
  - Publishing before `store_totals` is generated would fail (trajectory ends with `publication_accepted` only after `aggregate`).  

**Preserved Alternatives**  
- Other workflows might achieve `store_totals` via different paths (e.g., if `source_rows` were preprocessed differently). This example does not confirm universal dependencies.  

**Cited Trajectory**: R07 (successful completion with 4 calls).
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Work Order Processing

**Supported Rule:**  
Expanding the period group (`expand_period`) is necessary to unlock the required `source_rows` output, which is the deliverable for the work order. This step must be completed before publishing.

**Applicability:**  
- The trajectory shows that `source_rows` became available in `available_outputs` *only after* `expand_period` was executed (Step 3). This establishes a dependency between period expansion and the deliverable.  
- Other expansions (`expand_store`, `expand_account`) were performed but are not definitively required for the deliverable. Their inclusion in this case may be part of a broader process or unrelated to the specific target (`source_rows`).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_period` alone suffice to generate `source_rows` without expanding store or account groups? The evidence does not rule this out, as the trajectory included additional expansions but did not test minimal steps.  
- **Evidence-Ruled-Out Case:** The trajectory does not confirm that expanding store or account groups is *required* for the deliverable. However, the initial `available_outputs` included `store_expanded` and `account_expanded` as missing, suggesting they might be prerequisites for other steps (e.g., indexing or mapping).  

**Trajectory Reference:**  
- **ID:** R08  
- **Key Observations:**  
  - After `expand_period` (Step 3), `source_rows` appeared in `available_outputs`.  
  - `publish` succeeded immediately after this step, confirming that `source_rows` met the deliverable.  
  - `expand_store` and `expand_account` were executed but did not directly influence the deliverable’s availability.  

**Alternative Explanations:**  
- The system may require all three expansions (`store`, `account`, `period`) for internal consistency, even if only `source_rows` is explicitly needed.  
- The order of expansions (store → account → period) might be arbitrary, as independent operations can be reordered.  

**Conclusion:**  
Prioritize `expand_period` to unlock `source_rows`, but retain flexibility for other expansions unless explicitly required by the deliverable. Further testing is needed to confirm minimal dependencies.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule**:  
When the work order's target is to attach the account dictionary (`dictionary_attached`), the `load_dictionary` tool is both necessary and sufficient to complete the required output, provided the worksheet is already prepared (e.g., expansions or prerequisites are already satisfied).  

**Applicability**:  
- **Observed Conditions**: In trajectory R09, `load_dictionary` was executed directly after an `inspect` and `expand_period`, and it produced `dictionary_attached`, which satisfied the `target` requirement. Publication succeeded immediately afterward.  
- **Prerequisite State**: The worksheet must already contain the base worksheet and any exposed groups (e.g., `account_expanded`, `store_expanded`) from the starting stock, as these were present in the initial state.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `load_dictionary` be executed without prior expansions (e.g., `expand_period`)? The evidence does not rule this out, as the trajectory included `expand_period` but it is unclear if it was strictly required.  
- **Alternative Explanations**: The `expand_period` step might have been redundant for this task, but it could have been necessary to unlock `source_rows` for downstream mapping (though not required here).  

**Evidence-Ruled-Out Cases**:  
- **Unnecessary Steps**: Aggregation (`aggregate`), mapping (`map_lines`), and indexing (`index_accounts`) were not required for this task, as their outputs (`store_totals`, `mapped_rows`, `account_index`) were not part of the `required_output` or `target`.  

**Caveat**:  
A single trajectory cannot confirm that `load_dictionary` is *always* sufficient for dictionary attachment. Alternative scenarios (e.g., missing expansions, conflicting prerequisites) remain untested.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Mapping Line Assignment Workflow

**Supported Rule:**  
When the deliverable requires `mapped_rows` (reporting-line detail), the necessary sequence is:  
1. `expand_account` (to access account groups)  
2. `index_accounts` (to link source accounts to supplier keys)  
3. `expand_period` (to resolve time-based groupings)  
4. `map_lines` (to assign reporting lines to postings)  
5. `publish` (to submit the completed worksheet).  

**Applicability:**  
This sequence was successful in trajectory **R10** where `mapped_rows` was the target. The initial stock included `store_expanded` and `dictionary_attached`, bypassing the need for `expand_store` or `load_dictionary`. The steps align with dependencies: `map_lines` requires `source_rows` (unlocked by `expand_period`) and `account_index` (from `index_accounts`).  

**Unresolved Cases:**  
- **Untested Possibilities:**  
  - Whether `expand_store` is required if `store_expanded` is absent.  
  - If `load_dictionary` is needed when `dictionary_attached` is missing.  
  - Alternate orderings of expansions (e.g., `expand_period` before `expand_account`).  

**Evidence-Ruled-Out Cases:**  
- **Aggregate** and **load_dictionary** were unnecessary here, as the deliverable did not require `store_totals` or a new dictionary. Their omission did not trigger failures, suggesting they are not mandatory for `mapped_rows` when initial stock includes required assets.  

**Caveat:**  
A single trajectory cannot confirm universal rules. For example, if `source_rows` were missing without `expand_period`, the workflow might fail. Always verify prerequisites via `inspect` if initial stock is uncertain.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Prerequisite Validation for Expansion Operations

**Supported Rule:**  
The `expand_account` tool requires the presence of `source_rows` in the worksheet before it can be applied successfully. This is inferred from the failure of step 4 in trajectory R11, where `expand_account` caused a candidate void despite prior completion of `load_dictionary` and `index_accounts`. The absence of `source_rows` in available outputs (as noted in initial missing outputs) suggests this prerequisite was unmet.

**Applicability:**  
This rule applies to any expansion operation (`expand_account`, `expand_period`, `expand_store`) that depends on structured input data. The evidence rules out applying such tools without their required input rows, which are typically generated by `map_lines` (producing `mapped_rows`) or supplied via `base_worksheet`.

**Unresolved Cases:**  
- Whether `source_rows` could be derived from other outputs (e.g., `base_worksheet` directly) without `map_lines` remains untested.  
- The exact dependency graph between `index_accounts` and expansion tools is unclear, as `index_accounts` completed without triggering expansion.  

**Cited Evidence:**  
- Trajectory R11: `expand_account` failed after `index_accounts` (step 4), with `source_rows` missing from available outputs.  
- Public instructions: Processing voids if applied with missing prerequisites.  

**Alternative Explanations:**  
- The `base_worksheet` might implicitly contain `source_rows`, but this was not validated in the trajectory.  
- A different tool (e.g., `map_lines`) might have been required before expansion, but its omission was not explicitly tested here.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Account Index Dependency

**Supported Rule:**  
To generate the `account_index` output, the `load_dictionary` tool must be executed before `index_accounts`. This ensures the account dictionary is attached to the workbook, providing the necessary mapping data for indexing.

**Applicability:**  
- **Required Prerequisite:** `load_dictionary` (produces `dictionary_attached`) must precede `index_accounts` in the workflow.  
- **Evidence:** In trajectory **R12**, calling `index_accounts` without first attaching the dictionary caused the candidate to be voided (observed in step 4). The `dictionary_attached` output was missing from `available_outputs` at that stage.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `index_accounts` succeed if the dictionary was already present in the `base_worksheet` (not explicitly stated in `starting_stock`)?  
- **Alternative Explanations:** The failure might also depend on other untested prerequisites (e.g., `account_expanded` or `source_rows`), but the evidence directly links the void to the missing dictionary.  

**Trajectory Reference:**  
- **R12** failed at step 4 when `index_accounts` was called without `dictionary_attached`.  
- **Observation:** `available_outputs` at step 4 did not include `dictionary_attached`, confirming the missing prerequisite.  

**Actionable Insight:**  
Always call `load_dictionary` before `index_accounts` to avoid voiding the candidate. This rule is specific to workflows requiring an account index and does not generalize to other outputs like `store_totals` or `mapped_rows`.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Period Expansion Prerequisites

**Supported Rule:**  
Expanding the period group (`expand_period`) requires completing prerequisite operations (e.g., `index_accounts` or `map_lines`) before attempting it. This is inferred from the failure in trajectory **R13** when `expand_period` was attempted without prior preparation, leading to an irreversible void. The system's feedback indicates that missing prerequisites invalidate the operation.

**Applicability:**  
- **Required Output:** `period_expanded` (target for "Period handoff").  
- **Critical Dependency:** Ensure `account_index` or `mapped_rows` are generated before calling `expand_period`.  
- **Observations:** In R13, `expand_store` succeeded, but `expand_period` failed, suggesting dependencies not met (e.g., no `account_index` or `mapped_rows` in available outputs at step 4).

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_period` succeed if `index_accounts` or `map_lines` are completed first? (Not confirmed in this trajectory.)  
- **Alternative Explanations:** The failure might also depend on untested factors (e.g., worksheet state post-`expand_store`, or missing dictionary mappings).  

**Key Takeaway:**  
A single failure (R13) rules out direct `expand_period` without prerequisites but does not confirm that all such dependencies are universally required. Future tasks should test whether prerequisite steps (e.g., `index_accounts`) enable `expand_period` success.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Dictionary Attachment and Expansion Order

**Supported Rule:**  
If the worksheet already includes `dictionary_attached` in `starting_stock`, invoking `load_dictionary` is redundant and voids the candidate. This is confirmed by trajectory R14, where calling `load_dictionary` after `dictionary_attached` was present in the initial state caused irreversible failure (observation: `"candidate_voided": true`).

**Applicability:**  
- **Untested Possibility:** The order of expansions (e.g., `expand_account` or `expand_period` before `expand_store`) might be necessary to unlock `source_rows`, but this remains untested in R14.  
- **Evidence-Ruled-Out Case:** Reusing `load_dictionary` when `dictionary_attached` is already present is invalid and terminates the order.  

**Unresolved Cases:**  
- Whether `expand_account` or `expand_period` are prerequisites for generating `source_rows` (trajectory R14 did not attempt these steps).  
- Whether `map_lines` or `aggregate` could complete the deliverable without full expansion (trajectory R14 failed before testing these).  

**Alternative Explanations:**  
The failure in R14 might have been avoided by skipping `load_dictionary` and proceeding to expand account/period groups, but this remains speculative.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Mapping Requires Source Rows**

**Established Rule**:  
The `map_lines` operation **requires** the presence of `source_rows` in the worksheet. Attempting to apply `map_lines` without this prerequisite results in an irreversible failure (candidate void), as observed in step 4 of trajectory **R15**. This is confirmed by the terminal outcome where the operation failed despite prior successful steps.

**Untested Possibility**:  
Whether `expand_period` (which produces `period_expanded`) could generate or expose `source_rows` as a prerequisite for `map_lines`. The evidence does not rule this out, as `expand_period` was not attempted in this trajectory.

**Alternative Explanations**:  
- The `source_rows` might be implicitly generated by another untested operation (e.g., `expand_store` or `expand_account`).  
- The `base_worksheet` might already contain `source_rows` but was not explicitly listed in `available_outputs` due to an expansion step not being performed.  

**Applicability**:  
This rule applies to any task requiring `map_lines` as part of the workflow. The failure in **R15** demonstrates that `source_rows` must be explicitly available (via expansion or supply) before mapping can proceed.  

**Unresolved Case**:  
The trajectory does not confirm whether `source_rows` can be derived from existing outputs (e.g., `base_worksheet`) without explicit expansion. This remains an open question for future tasks.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: *Index Accounts Before Mapping Lines*

**Observations:**  
In trajectory **R16**, calling `map_lines` after `load_dictionary` and `expand_period` caused an irreversible void. The `account_index` (required for mapping source accounts to supplier keys) was never generated, suggesting `index_accounts` was a missing prerequisite. The available outputs after `load_dictionary` included `source_rows` but not `account_index`, which may have left `map_lines` without necessary account linkage data.

**Established Rules:**  
- **`map_lines` requires `account_index`**: The void after `map_lines` implies this operation depends on prior indexing of accounts.  
- **`index_accounts` must precede `map_lines`**: Without `account_index`, mapping lines fails, as seen in R16.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested**: Whether `index_accounts` could have been used earlier (e.g., before `load_dictionary`) to avoid conflicts.  
- **Ruled Out**: Using `map_lines` without first generating `account_index` (confirmed by the void in R16).  

**Alternative Explanations:**  
The failure might also stem from missing `dictionary_attached` or incomplete period expansion, but the void occurred specifically after `map_lines`, pointing to the `account_index` dependency.  

**Applicability:**  
This skill applies to workflows requiring `mapped_rows` and `store_totals`, where account indexing is a logical precursor to line mapping. Further testing is needed to confirm if this dependency holds universally.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Indexing Accounts Before Mapping Lines

**Supported Rule**:  
The `index_accounts` operation must be completed before `map_lines` to assign reporting lines to source accounts. This is evidenced by the successful execution of `index_accounts` in trajectory **R17** (step 2), which produced the `account_index` required for subsequent mapping operations. Without this index, `map_lines` cannot link postings to reporting lines.

**Applicability**:  
- **Required for deliverable**: The target output `mapped_rows` depends on `account_index` (produced by `index_accounts`).  
- **Order dependency**: `index_accounts` must precede `map_lines` (as observed in R17).  

**Unresolved Cases**:  
- **Untested possibility**: Whether `map_lines` alone suffices for publication, or if additional steps (e.g., `expand_store`) are required.  
- **Evidence rules out**: Aggregation (`aggregate`) as a necessary step here, as its application in R17 (step 4) voided the candidate and ended the order. Aggregation produces `store_totals`, which is unrelated to the deliverable requiring `mapped_rows`.  

**Alternative Explanations**:  
- The failure in R17 may stem from premature aggregation, but the evidence does not confirm whether `map_lines` would succeed if attempted next.  
- The `inspect` step (R17, step 3) confirmed `account_index` was available, but no attempt was made to use it for `map_lines`.  

**Cited Trajectory**:  
- **R17**: `index_accounts` succeeded (step 2), but `aggregate` failed (step 4).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Expand Period Group When Required Output Is Period Key Materialization**

**Observations Establish:**  
- The required output `period_expanded` was not achieved in trajectory R18, leading to publication rejection.  
- Expanding `store` and `account` groups (steps 2–3) did not fulfill the task, indicating these actions alone are insufficient for period key materialization.  
- The `expand_period` tool was not invoked, leaving its necessity untested.  

**Untested Possibility:**  
- Applying `expand_period` might be required to materialize the period key, as the task explicitly demands it.  

**Evidence Rules Out:**  
- Completing the task via `expand_store` and `expand_account` alone (as done in R18) is insufficient.  

**Applicability & Alternatives:**  
- This rule applies when the deliverable explicitly requires `period_expanded` and no prior `expand_period` action is recorded.  
- Alternative explanations (e.g., missing prerequisites for `expand_period`, or other untried tool sequences) remain possible but unresolved.  

**Trajectory Reference:**  
- R18: `expand_store` and `expand_account` failed to meet the target; `expand_period` was untested.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Account Index Dependency for Publication**

**Observations Established:**
- To fulfill the deliverable requiring `account_index`, the `index_accounts` tool must be executed **before** attempting publication.  
- The trajectory shows that publication failed (`publication_rejected`) despite completing `expand_period` and inspecting the worksheet, because `account_index` (the required output) was never generated.  
- The `account_expanded` was present in `starting_stock`, but this alone does not trigger `index_accounts`—explicit invocation is required.  

**Untested Possibilities vs. Ruled-Out Cases:**
- **Ruled out**: The assumption that `account_expanded` in `starting_stock` automatically produces `account_index` is invalid. The `index_accounts` tool must be explicitly applied.  
- **Untested**: Whether `load_dictionary` (which produces `dictionary_attached`) is a prerequisite for `index_accounts` (not addressed in this trajectory).  

**Applicability & Alternatives:**
- This skill applies to work orders requiring `account_index` as a deliverable. However, this single example does not confirm if `index_accounts` always requires `account_expanded` or if other prerequisites (e.g., `load_dictionary`) might be necessary in other contexts.  
- Alternative explanations (e.g., missing `source_rows` or incomplete expansions) are not ruled out here, but the failure directly points to the absence of `account_index`.  

**Trajectory Reference:**  
- **ID**: R19  
- **Critical Observation**: Publication failed despite `expand_period` completion, confirming `account_index` was missing.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Publish When Required Output Is Available**

**Supported Rule**:  
If the required deliverable (`source_rows`) becomes available after expanding period groups (`expand_period`), publish immediately without further processing. This is supported by the trajectory where `source_rows` was present in `available_outputs` after **step 3** (expand_period), but the order continued with unnecessary steps (`map_lines`, `aggregate`) before failing publication. The evidence suggests that premature processing of unrelated tools (e.g., aggregation) may invalidate the deliverable or trigger publication rejection.

**Applicability**:  
- **Tested Case**: In trajectory **R20**, `source_rows` was available after `expand_period` (step 3), but the order proceeded to `map_lines` and `aggregate`, leading to a failed publication. This implies that **publishing earlier** (after step 3) might have succeeded.  
- **Untested Possibility**: Publishing directly after `expand_period` (when `source_rows` is available) could fulfill the deliverable.  
- **Evidence-Ruled-Out Case**: The trajectory’s failed publication after `aggregate` (step 5) confirms that **aggregation is not required** for the deliverable `source_rows`.

**Unresolved Cases**:  
- The trajectory does not confirm whether `source_rows` alone satisfies the deliverable (e.g., whether additional mapping or indexing is needed).  
- Alternative explanations (e.g., `source_rows` requiring further validation) remain possible, as a single example cannot establish an "always" rule.

**Caveat**:  
This skill assumes that `source_rows` meets the deliverable’s requirements as defined in the work order. Further testing is needed to confirm whether intermediate steps like `map_lines` or `aggregate` are ever necessary for publication.
</trajectory_skill>