<trajectory_skill id="R01">


### Provisional Skill: Account Expansion for Handoff

**Supported Rule**:  
When the required output is `account_expanded` (as in *R01*), the correct action is to call `expand_account` immediately after inspection to materialize source account codes. This satisfies the deliverable and enables successful publication.

**Applicability**:  
- **Observations**: In *R01*, `expand_account` produced `account_expanded` (confirmed via `available_outputs` post-step 2), which directly fulfilled the work order's target.  
- **Resource Efficiency**: The trajectory used 4 calls (inspect → expand_account → inspect → publish), but the minimum required was 2, suggesting redundant inspections may not be necessary.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: No need to call `expand_period`, `expand_store`, or `index_accounts` in this case, as `account_expanded` was the sole required output.  
- **Untested Alternatives**: Other paths (e.g., `load_dictionary` first, or reordering operations) were not explored here but remain valid in other contexts.  

**Reservations**:  
A single trajectory cannot confirm that `expand_account` is universally sufficient for `account_expanded`—edge cases may require additional steps (e.g., dictionary resolution). Always verify prerequisites via `inspect` before applying expansions.  

**Cited Evidence**:  
- *R01*: `expand_account` → `account_expanded` (step 2).  
- Terminal success after publication (step 4).
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: Direct Expansion for Required Output

**Supported Rules:**
- If the required output is `store_expanded`, directly apply `expand_store` without unnecessary intermediate steps (e.g., `expand_account`).
- Publication is valid once `store_expanded` is present in `available_outputs`, regardless of other expansions.

**Applicability:**
- Trajectory **R02** demonstrates that `expand_store` alone suffices to meet the target of materializing the store key. The `expand_account` step was unnecessary and increased call count beyond the minimum (3 vs. 4 calls used).
- The evidence rules out dependencies between `expand_account` and `expand_store` for this task, as the latter alone completed the deliverable.

**Unresolved Cases:**
- Alternative explanations for `expand_account` (e.g., hidden dependencies not observed in this trajectory) remain possible but untested. Future tasks should verify if such dependencies exist in other contexts.

**Observations:**
- After `expand_store` (Step 3), `store_expanded` was present in `available_outputs`, confirming the deliverable was met.
- The `expand_account` step (Step 2) did not contribute to the required output and was not required for publication.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Period Expansion for Handoff

**Established Rule**:  
When the required deliverable is to "materialize the period key on records" (i.e., produce `period_expanded`), applying the `expand_period` tool directly achieves this. Trajectory **R03** confirms this: after expanding the period group, `period_expanded` appeared in `available_outputs`, enabling successful publication.

**Applicability**:  
This rule applies when the target is explicitly `period_expanded` and no additional dependencies (e.g., account or store expansions) are mandated by the work order. The trajectory shows that `expand_period` alone sufficed for the task, even though other expansions were performed earlier.

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_period` fail if prerequisite steps (e.g., `expand_account` or `load_dictionary`) were missing? The evidence does not rule this out, as the trajectory included prior expansions but did not test isolation.  
- **Alternative Explanations**: The initial `expand_account` and `expand_store` steps might have been part of a broader workflow, but they were not strictly necessary for this specific deliverable. The evidence does not confirm or refute their relevance here.  

**Preserved Alternatives**:  
Other tools (e.g., `aggregate`, `map_lines`) were not tested in this scenario and may be required for different deliverables. This skill focuses only on the confirmed path for `period_expanded`.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Index Accounts for Account Index Delivery

**Supported Rule**:  
When the required deliverable is the `account_index` (as in work order `ledger-r11-training-04`), the `index_accounts` tool must be applied to generate the output. This is confirmed by the trajectory where `index_accounts` was the only processing step needed to fulfill the target, followed by publication.

**Applicability**:  
- **Observations**: The trajectory establishes that `index_accounts` produces `account_index` directly (step 2). Inspection confirmed the output was available before publication (step 3).  
- **Untested Possibility**: Other operations (e.g., `expand_account`, `map_lines`) might be prerequisites in different configurations, but this case does not require them.  
- **Evidence-Ruled-Out Cases**: Operations like `aggregate` or `load_dictionary` are unnecessary here, as their outputs (`store_totals`, `dictionary_attached`) were already present in the starting stock or irrelevant to the target.

**Unresolved Cases**:  
This example does not confirm whether `index_accounts` always requires prior expansions (e.g., `expand_account`) or if the `dictionary_attached` state affects its execution. Alternative explanations (e.g., `dictionary_attached` preloaded necessary mappings) remain plausible but untested here.

**Cited Trajectory**:  
- **ID**: R04  
- **Key Observations**:  
  - `index_accounts` completed successfully (step 2), producing `account_index`.  
  - Publication succeeded after confirming `account_index` was available (step 4).  
  - No expansions or mappings were required for this task.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Map Lines After Period Expansion for Reporting-Line Detail**

**Supported Rules:**  
- When the deliverable requires `mapped_rows` (e.g., "Reporting-line detail"), **expand the period group** first to unlock `source_rows`, which are prerequisites for `map_lines`.  
- **Index accounts** (`index_accounts`) must be performed before mapping if the `account_index` is not already present in `starting_stock`.  
- **Avoid expanding store or account groups** unless explicitly required by missing outputs (e.g., `store_expanded` or `account_expanded` are already in `starting_stock`).  

**Applicability:**  
This sequence was validated in trajectory **R05** (successful task). The steps `index_accounts → expand_period → map_lines → publish` achieved the target output `mapped_rows` with minimal calls.  

**Unresolved Cases:**  
- **Untested possibility:** Could `expand_account` or `load_dictionary` also unlock prerequisites for `map_lines`? (Not ruled out here, as this trajectory did not test alternatives.)  
- **Evidence rules out:** Expanding `store` or `account` groups was unnecessary here, as their outputs were already present in `starting_stock`.  

**Alternative Explanations:**  
- If `source_rows` were missing due to a different cause (e.g., unexpanded period), the same rule applies. However, other configurations (e.g., missing `account_index`) might require `index_accounts` before mapping.  

**Cited Trajectory:** R05 (terminal task_success, 4/4 steps correct).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Map Lines After Dictionary and Indexing for Reporting-line Detail**

**Supported Rules**  
- **Required Output Dependency**: To deliver `mapped_rows`, first attach the account dictionary (`load_dictionary`) and build the account index (`index_accounts`). These prerequisites enable `map_lines` to assign reporting lines to source accounts.  
- **Minimal Processing Path**: The trajectory confirms that `load_dictionary` → `index_accounts` → `map_lines` → `publish` completes the task in 4 calls, using the fewest steps. No expansions or aggregations were needed because `account_expanded`, `period_expanded`, and `store_expanded` were already in `starting_stock`.  

**Applicability**  
- This sequence applies when the deliverable is `mapped_rows` and the worksheet already contains expanded groups (`account_expanded`, etc.).  
- **Untested Possibility**: Could `index_accounts` precede `load_dictionary`? The evidence does not rule this out, but the successful trajectory used the order above.  
- **Ruled Out**: Expansions (`expand_account`, `expand_period`, `expand_store`) and aggregation (`aggregate`) were unnecessary here, as their outputs were already present in `starting_stock`.  

**Unresolved Cases**  
- Alternative paths (e.g., reordering `load_dictionary` and `index_accounts`) are not tested in this trajectory.  
- Whether `map_lines` could reuse partially completed outputs if interrupted is unspecified.  

**Cited Evidence**  
- Trajectory **R06** successfully achieved `mapped_rows` via the above steps, with `publish` accepting the worksheet.  
- Observations confirm `dictionary_attached` and `account_index` were prerequisites for `map_lines`.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Index Accounts → Map Lines → Aggregate → Publish**

**Supported Rules**  
- **Prerequisite Sequence**: The trajectory confirms that `index_accounts` (to create `account_index`) must precede `map_lines` (to generate `mapped_rows`), which in turn must precede `aggregate` (to produce `store_totals`). This sequence satisfies the dependency chain required for publication.  
- **Publication Trigger**: When `store_totals` is available and matches the deliverable (`"Deliver one signed total per period, store and reporting line"`), `publish` succeeds.  

**Applicability**  
- This sequence applies when the worksheet starts with `starting_stock` including `source_rows`, `account_expanded`, `period_expanded`, and `store_expanded`, and the required outputs `account_index`, `mapped_rows`, and `store_totals` are missing.  

**Unresolved Cases**  
- **Alternative Orders**: The evidence does not rule out reordering independent operations (e.g., `load_dictionary` or `inspect`) but confirms that `index_accounts → map_lines → aggregate` is necessary for `store_totals`.  
- **Edge Cases**: Whether partial expansions (e.g., only `expand_store` vs. all three expansions) could suffice remain untested.  

**Evidence**  
- Trajectory **R07** demonstrates this sequence completed in 4 calls with 100% efficiency (`qualified_call_efficiency`: 1.0).  
- Observations show `aggregate` failed if called before `map_lines` (prerequisite missing), but this case avoided that by following the sequence.  

**Untested Possibility**  
- Could `aggregate` bypass `map_lines` if `mapped_rows` were already present? The evidence does not address this.  

---  
This skill is provisional and context-dependent on the initial worksheet state and deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Period Expansion Enables Source Rows

**Supported Rule**:  
Expanding the period group (`expand_period`) after account and store expansions is necessary to generate the required `source_rows` output for the deliverable. This is evidenced by the trajectory where `source_rows` became available only after `expand_period` was executed (Step 3), enabling successful publication (Step 4).

**Applicability**:  
- **Prerequisite Expansions**: Account (`expand_account`) and store (`expand_store`) expansions must precede period expansion in this case, as their outputs were already available when `expand_period` was applied.  
- **Publication Dependency**: The deliverable requires `source_rows`, which is only produced by `expand_period` in this instance.  

**Unresolved Cases**:  
- It is untested whether `expand_period` alone could generate `source_rows` without prior account/store expansions. The evidence here does not rule out alternative dependencies (e.g., dictionary attachment or mapping steps).  
- Other trajectories might require different sequences or additional steps (e.g., `map_lines` or `index_accounts`) to unlock `source_rows`.  

**Cited Trajectory**:  
- **ID**: R08  
- **Observations**:  
  - `source_rows` appeared in `available_outputs` only after `expand_period` (Step 3).  
  - Publication succeeded immediately after this step, confirming `source_rows` met the deliverable.  

**Note**: This rule applies to this specific instance. A single example cannot establish universal dependencies; alternative explanations (e.g., implicit prerequisites) remain possible.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment Workflow

**Established Rule**:  
When the required deliverable is `dictionary_attached`, the `load_dictionary` tool is both necessary and sufficient to complete the work order. This is confirmed by trajectory **R09**, where invoking `load_dictionary` produced the required output, enabling successful publication without additional steps.

**Applicability**:  
This rule applies when:  
- The target task explicitly requires attaching an account dictionary (`dictionary_attached`).  
- No prior operations (e.g., `index_accounts`, `map_lines`) are prerequisites, as seen in R09’s initial state.  

**Untested Possibilities**:  
- Whether alternative tools (e.g., `index_accounts`) could also generate `dictionary_attached` in different contexts.  
- If additional steps (e.g., `inspect` for validation) are required in cases with conflicting or missing prerequisites.  

**Evidence-Ruled-Out Cases**:  
- The need for `map_lines` or `aggregate` in this specific task, as their outputs (`mapped_rows`, `store_totals`) were irrelevant to the deliverable.  
- The necessity of expanding groups (`expand_account`, `expand_period`) beyond what was already provided in the starting stock.  

**Unresolved Cases**:  
A single example (R09) cannot confirm that `load_dictionary` is universally sufficient for all `dictionary_attached` tasks. Alternative workflows may exist if the starting stock lacks `account_expanded` or if the dictionary requires preprocessing.  

**Cited Trajectory**:  
- **R09**: `load_dictionary` directly satisfied the deliverable, bypassing unnecessary operations.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Mapping Workflow for Reporting-Line Assignment**

**Supported Rule:**  
When the deliverable requires `mapped_rows` (assigning reporting lines to source accounts), the sequence **expand_store → index_accounts → expand_period → map_lines → publish** is effective. This order ensures prerequisites like `source_rows` (from `expand_period`) and `account_index` (from `index_accounts`) are available before mapping.

**Applicability:**  
- **Required Output:** `mapped_rows` (as in this trajectory).  
- **Prerequisites:** `account_expanded`, `dictionary_attached`, and `base_worksheet` (initially supplied).  
- **Critical Steps:**  
  - `expand_store` and `expand_period` unlock structural data (`store_expanded`, `source_rows`).  
  - `index_accounts` links accounts to supplier records.  
  - `map_lines` applies reporting lines to postings.  

**Unresolved Cases:**  
- **Untested Possibilities:** Could `expand_account` or `load_dictionary` be reordered? Not ruled out here.  
- **Ruled Out:** Aggregation (`aggregate`) is unnecessary for this deliverable (target is `mapped_rows`, not `store_totals`).  

**Observations from R10:**  
- `expand_period` was required to generate `source_rows`, a prerequisite for `map_lines`.  
- `index_accounts` must precede `map_lines` to ensure account-to-record linkage.  
- Publication succeeded only after `mapped_rows` was explicitly produced.  

**Limitations:**  
This trajectory does not confirm whether alternative sequences (e.g., `expand_account` first) would also work. Further testing is needed to generalize beyond this case.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Prerequisite Validation for Store Expansion

**Supported Rule**:  
Expanding the store group (`expand_store`) requires ensuring that prerequisite outputs (e.g., `mapped_rows`, `account_index`, or `dictionary_attached`) are available. In trajectory **R11**, the attempt to call `expand_store` after `load_dictionary` and `index_accounts` failed, indicating that the worksheet lacked necessary preconditions for store expansion at that stage.

**Applicability**:  
- **Untested Possibility**: The store expansion might succeed if preceded by `map_lines` (to generate `mapped_rows`) or other dependencies not tested here.  
- **Evidence-Ruled-Out Case**: Directly calling `expand_store` without verifying prerequisites (e.g., missing `mapped_rows` or unresolved group exposure) voids the candidate, as observed in R11 (step 4).

**Unresolved Cases**:  
- Whether `expand_store` depends on `map_lines` or `aggregate` is unconfirmed.  
- The exact prerequisites for "exposed store groups" are not explicitly documented in the tool descriptions.  

**Observations**:  
- Trajectory **R11** shows `expand_store` fails when called prematurely (step 4), even after `load_dictionary` and `index_accounts`.  
- The worksheet’s `available_outputs` at failure did not include `mapped_rows` or `store_expanded`, suggesting incomplete processing.  

**Actionable Insight**:  
Before invoking `expand_store`, verify that all required intermediate outputs (e.g., `mapped_rows`, `account_index`, `dictionary_attached`) are present and that the store group is explicitly exposed. This avoids candidate voiding and aligns with the "single-use processing" constraint.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Account Index Dependency

**Observations:**  
- In trajectory **R12**, attempting `index_accounts` immediately voided the candidate and ended the order.  
- At the time of failure, the worksheet had `account_expanded` (from starting_stock) but **no evidence of `dictionary_attached`** (the output of `load_dictionary`).  
- The required output `account_index` was never produced, and the task failed despite completing expansions (`store_expanded`, `period_expanded`, `source_rows`).  

**Supported Rule:**  
To execute `index_accounts` successfully, **`load_dictionary` must be performed first** to attach the account dictionary (`dictionary_attached`). This is implied by the irreversible failure when `index_accounts` was called without this prerequisite.  

**Untested Possibility:**  
The failure might also depend on other prerequisites (e.g., `account_expanded` being incomplete or misaligned with the dictionary). However, the evidence **rules out** the possibility that `index_accounts` can proceed without `dictionary_attached`.  

**Alternative Explanations Preserved:**  
- The supplier’s batch might have contained incomplete account data, but this is not confirmed.  
- The `account_expanded` state might require further processing (e.g., mapping) before indexing, but the tool descriptions do not specify this dependency.  

**Applicability:**  
For tasks requiring `account_index`, prioritize `load_dictionary` before `index_accounts`. This aligns with the observed failure in R12 and the tool’s description of `index_accounts` as dependent on supplier record keys.  

**Unresolved Case:**  
Whether `map_lines` or other operations are required before `index_accounts` remains untested in this trajectory.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Period Expansion Prerequisites

**Observations from Trajectory R13:**  
- `expand_period` failed with irreversible void when called directly after `expand_account`.  
- The required output `period_expanded` was not achieved, despite completing `account_expanded`.  
- The failure occurred despite sufficient work units (6 remaining) and no prior voids.  

**Established Rules:**  
- `expand_period` **requires untested prerequisites** (e.g., `map_lines`, `index_accounts`, or `load_dictionary`) not explicitly validated in this trajectory.  
- Directly calling `expand_period` **without prior mapping or indexing** is **ruled out** as a viable path for this task.  

**Untested Possibilities:**  
- `expand_period` might succeed if preceded by `map_lines` (to assign reporting lines) or `index_accounts` (to link accounts).  
- The failure could also depend on missing dictionary entries or incomplete base worksheet data.  

**Limitations:**  
- A single trajectory cannot confirm or refute dependencies between operations.  
- Alternative explanations (e.g., missing `source_rows`, incomplete `dictionary_attached`) remain unresolved.  

**Actionable Insight:**  
For period expansion, prioritize mapping or indexing steps before attempting `expand_period`. Verify dictionary completeness and source data availability.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Prerequisite Validation for Dictionary Attachment

**Supported Rule:**  
The `load_dictionary` tool **requires** the `account_index` output to be present before it can succeed. This is inferred from the failure in trajectory R14, where `load_dictionary` caused a voided candidate despite being called after `expand_account` but before `index_accounts` was executed. The absence of `account_index` (produced by `index_accounts`) likely triggered the irreversible failure.

**Applicability:**  
- **Confirmed Dependency:** `load_dictionary` depends on `account_index`.  
- **Actionable Insight:** Always invoke `index_accounts` before `load_dictionary` to avoid voiding the candidate.  

**Unresolved Cases:**  
- Whether `expand_period` or `expand_store` are prerequisites for `map_lines` (not tested in this trajectory).  
- If `dictionary_attached` (a starting_stock item) interacts with `load_dictionary` differently than implied by the failure.  

**Observations Cited:**  
- In R14, `load_dictionary` failed after `expand_account` but before `index_accounts` (step 4).  
- The terminal state shows `account_index` was never generated, aligning with the missing prerequisite hypothesis.  

**Alternative Explanations Preserved:**  
- The failure might stem from a missing `dictionary_attached` prerequisite (though it was in starting_stock).  
- The `expand_account` output might have been insufficient for `load_dictionary` without additional preprocessing.  

**Rule Boundaries:**  
This skill applies only to cases where `load_dictionary` is used in conjunction with account-indexing workflows. It does not address other tools like `aggregate` or `map_lines` in this context.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Mapping Dependencies

**Supported Rule:**  
The `map_lines` operation requires `source_rows` to be available in the worksheet. If `source_rows` are missing, applying `map_lines` voids the candidate and ends the order.

**Applicability:**  
- Observed in trajectory **R15**: The attempt to call `map_lines` failed because `source_rows` were not present in the initial `starting_stock` or generated during the steps. This is confirmed by the terminal observation where the operation caused a `candidate_void` due to missing prerequisites.  
- The `source_rows` input is critical for `map_lines` (as per tool description: "Assign a reporting line to each original posting"). Without this input, the operation cannot proceed.

**Unresolved Cases:**  
- **Untested Possibility:** Could `source_rows` be generated by expanding a period or store group (e.g., via `expand_period` or `expand_store`)? The trajectory does not test this, as the available outputs only included `account_expanded`, `store_expanded`, and `dictionary_attached`.  
- **Alternative Explanations:** The absence of `source_rows` might stem from incomplete initial setup (e.g., missing supplier batch data). However, the public task context states that "the base worksheet already contains the supplier's batch," implying `source_rows` should be available by default. This discrepancy remains unresolved.  

**Actionable Insight:**  
Always verify the presence of `source_rows` before invoking `map_lines`. If absent, investigate whether expansions or supplier data loading (e.g., `expand_period`, `load_dictionary`) can generate the required input.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill:  
**When preparing to map lines, ensure the account index is built first.**  

#### Observations:  
- In trajectory **R16**, the attempt to `map_lines` failed after `load_dictionary` and `expand_period`, but **`index_accounts`** (which produces `account_index`) was never called. This suggests that `map_lines` may require prerequisites like `account_index` (not explicitly stated in tool descriptions but implied by the failure).  
- The terminal outcome indicates that the order ended due to `map_lines` voiding the candidate, even though `source_rows` and `dictionary_attached` were present.  

#### Untested Possibility vs. Ruled-Out Case:  
- **Untested possibility**: `map_lines` might succeed if `index_accounts` is performed before it (since `account_index` could link accounts to reporting lines).  
- **Ruled-out case**: The current trajectory confirms that `map_lines` cannot proceed without resolving dependencies (e.g., missing `account_index` or incomplete expansions).  

#### Notes:  
- A single example cannot establish an "always" rule, but this trajectory highlights a potential dependency between `index_accounts` and `map_lines`.  
- Alternative explanations (e.g., missing `period_expanded` or resource exhaustion) are not fully ruled out but are less directly supported by the observations.  

#### Applicability:  
This skill applies to tasks requiring `mapped_rows` or `store_totals`, where `map_lines` or `aggregate` are involved.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Map Lines After Indexing Accounts**

**Observations:**  
- The trajectory shows that `index_accounts` was successfully applied, producing `account_index` (confirmed in step 2).  
- The attempt to use `aggregate` failed (step 4), likely due to a missing prerequisite. The `aggregate` tool requires `mapped_rows` (as per the dependency chain: `source_rows` → `mapped_rows` → `store_totals`).  
- The required deliverable (`mapped_rows`) was never explicitly produced, and the episode ended with `task_success: false`.  

**Supported Rules:**  
1. **`index_accounts` must precede `map_lines`**: The `account_index` is required to assign reporting lines to source accounts (step 2 confirms `account_index` is available before any mapping attempt).  
2. **`aggregate` depends on `mapped_rows`**: The failed `aggregate` call (step 4) indicates the tool cannot be used without `mapped_rows`, which was not generated in this trajectory.  

**Untested Possibility:**  
- Whether `map_lines` alone (without aggregation) satisfies the deliverable. The work order targets "reporting-line detail," which may only require `mapped_rows`, not `store_totals`.  

**Unresolved Cases:**  
- The trajectory does not confirm if `map_lines` was ever attempted. The failure to publish suggests the deliverable was incomplete, but it is unclear whether this was due to missing `mapped_rows` or an unnecessary `aggregate` call.  

**Cited Trajectory:**  
- **R17**: `index_accounts` succeeded, but `aggregate` failed due to missing prerequisites. The required `mapped_rows` were never produced.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Expand Period Group for Period Key Materialization**

**Supported Rules:**  
- To achieve the required output `period_expanded` (targeting period key materialization), the `expand_period` tool must be applied.  
- The trajectory shows that expanding account and store groups (`expand_account`, `expand_store`) alone does not satisfy the publication requirement, as the terminal outcome rejects publication despite completing 2/3 of required outputs.  

**Applicability:**  
- This rule applies when the work order explicitly requires `period_expanded` as the deliverable. The failure in trajectory R18 (publication rejected after expanding account/store but not period) confirms that `expand_period` is a prerequisite for meeting the target.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** Expanding only account/store groups (without `expand_period`) is insufficient for publication.  
- **Untested:** Whether alternative paths (e.g., mapping or aggregation) could indirectly enable period key materialization.  

**Unresolved Cases:**  
- The trajectory does not confirm if `expand_period` alone is sufficient or if additional steps (e.g., `map_lines`, `aggregate`) are required post-expansion.  

**Cited Evidence:**  
- Trajectory R18: `expand_account` and `expand_store` completed but `period_expanded` missing → publication rejected.  
- Terminal outcome: `new_required_outputs_completed=2` (account_expanded, store_expanded) but `period_expanded` unmet.  

**Alternative Explanations Preserved:**  
- The system might require combining `expand_period` with other operations (e.g., `map_lines`) to finalize the period key.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Indexing Accounts for Batch Delivery

**Supported Rule**:  
To deliver the batch index (`account_index`), the `index_accounts` tool **must be applied** after ensuring the worksheet contains `account_expanded` (already in starting_stock). This step is **required** for publication, as evidenced by the failed attempt in trajectory **R19** where `index_accounts` was never called, and the required output `account_index` was missing.

**Applicability**:  
- **Confirmed Prerequisite**: `account_expanded` is present in starting_stock (per the work order).  
- **Critical Missing Step**: Trajectory **R19** failed because `index_accounts` was not invoked, directly preventing the generation of `account_index`.  
- **Publication Dependency**: The `publish` tool rejected the worksheet due to incomplete required outputs, confirming that `account_index` is a mandatory deliverable.

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: Expanding periods (`expand_period`) or inspecting the worksheet does **not** substitute for `index_accounts` (trajectory R19’s steps failed despite these actions).  
- **Unconfirmed**: Whether `load_dictionary` or `map_lines` are prerequisites for `index_accounts` (not tested in this trajectory).  

**Alternative Explanations**:  
- The supplier’s batch might already contain implicit indexing, but the trajectory shows no evidence of this.  
- The `account_expanded` state might require further processing (e.g., dictionary attachment), but this is not explicitly mandated by the tool descriptions.  

**Actionable Insight**:  
Always invoke `index_accounts` when `account_expanded` is present and `account_index` is a required output. Avoid redundant expansions (e.g., `expand_period`) unless explicitly needed for downstream operations.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Expand Store and Period Groups to Enable Source Rows**

**Supported Rule**:  
To deliver the required `source_rows` output, the `expand_store` and `expand_period` operations must be performed. These expansions unlock the `source_rows` data, which is explicitly listed as a required output in the work order. The trajectory confirms that `source_rows` becomes available after `expand_store` (step 2) and `expand_period` (step 3) are completed. 

**Applicability**:  
This rule applies when the deliverable explicitly requires `source_rows` and no further processing (e.g., mapping or aggregation) is mandated. The evidence from trajectory **R20** shows that `source_rows` is available mid-processing, but the agent proceeded with unnecessary steps (`map_lines`, `aggregate`), which increased call count and led to a failed publication. 

**Unresolved Cases**:  
- **Untested Possibility**: Publishing immediately after `expand_period` (step 3) might have succeeded, as `source_rows` was already available. This would reduce calls from 6 to 3 (steps 2–3).  
- **Evidence-Ruled-Out Possibility**: The `map_lines` and `aggregate` operations were not required for the deliverable. The `source_rows` output meets the task’s target of "one original posting per row with its period, store, source account, and signed amount" without further processing.  

**Caveats**:  
A single trajectory cannot confirm that `source_rows` **always** suffices for publication. Alternative explanations (e.g., hidden dependencies on `mapped_rows` or `store_totals`) remain possible but are inconsistent with the work order’s stated requirements.
</trajectory_skill>