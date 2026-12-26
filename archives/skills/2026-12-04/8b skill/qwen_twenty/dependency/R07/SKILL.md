<trajectory_skill id="R01">


### Skill: Expand Period Directly for Period-Expanded Output  
**Supported Rule**: When the required output is `period_expanded`, expanding the period group (`expand_period`) is sufficient to satisfy the deliverable, followed by publication.  
**Applicability**: This applies when the target explicitly requires `period_expanded` and no other grouping expansions (e.g., `store_expanded`, `account_expanded`) are needed.  
**Unresolved Cases**:  
- **Alternative Path**: If additional expansions (e.g., `expand_store`) were required, this trajectory would fail. However, the evidence here rules out such dependencies for the given target.  
- **Order Dependency**: The sequence `inspect → expand_period → publish` works here, but other valid sequences (e.g., `inspect → expand_period → index_accounts → publish`) might exist if other outputs were required.  

**Citation**: Trajectory `R01` demonstrates that `expand_period` directly produces `period_expanded`, enabling publication without further steps. The terminal success confirms this path is valid for the stated deliverable.  

**Note**: This rule is provisional and does not generalize to all scenarios (e.g., cases requiring multiple expansions or intermediate processing).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Account Expansion for Required Output**

**Supported Rules:**  
- **Necessity of `expand_account`:** To produce the required output `account_expanded`, the `expand_account` tool must be called. This is confirmed by the trajectory where `account_expanded` was generated after invoking `expand_account` (Step 3).  
- **Irrelevance of Other Expansions:** Expanding other groups (e.g., `period_expanded`) is not required for achieving the target output `account_expanded`. The trajectory included `expand_period` (Step 2), but the successful publication (Step 4) occurred without dependency on this step.  

**Applicability:**  
This rule applies when the deliverable explicitly requires `account_expanded` as the final output. Other expansions (e.g., `period_expanded`, `store_expanded`) may be performed if needed for downstream steps but are not mandatory for this specific output.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_account` be applied without prior expansions (e.g., `period_expanded`)? The trajectory does not confirm this, but the evidence does not rule it out.  
- **Alternative Explanations:** The inclusion of `expand_period` might be a red herring, or it could be part of a broader workflow not tied to the immediate deliverable.  

**Citation:**  
Trajectory `R02` demonstrates that `expand_account` directly produces `account_expanded`, and publication succeeds without requiring additional expansions. The terminal outcome (`task_success: true`) validates the sufficiency of `expand_account` alone for the stated deliverable.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Direct Expansion for Store Key Materialization**

**Supported Rule:**  
If the required output is `store_expanded`, the correct action is to apply the `expand_store` tool. This directly produces the necessary output without requiring intermediate steps like `expand_period` or `expand_account`, though these may be performed in parallel if needed for other dependencies.

**Applicability:**  
This rule applies when the target deliverable explicitly requires `store_expanded` as the final output. The trajectory confirms that `expand_store` generates this output directly, and its inclusion in the tool order aligns with the successful publication.

**Unresolved Cases:**  
- **Untested Possibility:** Could other tools (e.g., `aggregate`, `map_lines`) indirectly produce `store_expanded` through chained operations? The evidence does not explore this, so it remains untested.  
- **Ruled Out:** No other tool in the provided context produces `store_expanded` as a direct output. Tools like `expand_period` or `expand_account` generate unrelated outputs, and `aggregate` requires prior `mapped_rows` or `store_totals`, which are not part of the required deliverable here.

**Observations from Trajectory R03:**  
- `expand_store` was the critical step that added `store_expanded` to `available_outputs`, enabling publication.  
- The sequence of `expand_period` and `expand_account` did not interfere with the required output, indicating they are optional dependencies.  
- The terminal success confirms that `expand_store` alone suffices for the task, with no need for additional steps beyond the required output.  

**Alternative Explanations:**  
- If the deliverable required aggregated data (`store_totals`), `aggregate` would be necessary. However, the target explicitly demands `store_expanded`, making this irrelevant here.  
- If `store_expanded` depended on prior mappings or indexing, steps like `map_lines` or `index_accounts` might be required. However, the trajectory shows these are not prerequisites for the final output.  

This skill is valid for cases where `store_expanded` is the sole required output, but it does not generalize to scenarios involving other grouping keys or aggregated results.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Direct Indexing for Batch Handoff  
**Supported Rule**: When the target deliverable is `account_index` and `dictionary_attached` is already present in starting_stock, invoking `index_accounts` directly produces the required output without needing intermediate expansions (e.g., `expand_account`, `expand_period`, or `expand_store`).  
**Applicability**: Valid for work orders requiring a batch index linking source accounts to supplier keys, provided the dictionary is pre-attached and no grouping expansions are needed.  
**Unresolved Cases**:  
- **Untested Possibility**: Could expansions be required in scenarios with nested groupings (e.g., period-store-account hierarchies)?  
- **Evidence Rules Out**: This trajectory confirms that `index_accounts` suffices independently, bypassing expansion tools.  
**Observations**:  
- Trajectory R04 achieved success by calling `index_accounts` (step 2) and `publish` (step 4), skipping expansions.  
- The `inspect` steps confirmed `account_index` was available post-indexing, validating its sufficiency.  
**Note**: This does not establish an "always" rule; other workflows might require expansions, but this instance demonstrates direct indexing as valid.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rules:**  
1. **Indexing Accounts First:** `index_accounts` must precede `map_lines` to generate `account_index`, which is a prerequisite for assigning reporting lines.  
2. **Store Expansion Required:** `expand_store` is necessary to produce `source_rows`, which `map_lines` uses to map original postings.  
3. **Sequential Processing:** The order `index_accounts → expand_store → map_lines → publish` is optimal for achieving `mapped_rows` with minimal calls (4 steps).  

**Applicability:**  
- Valid when the target output is `mapped_rows` and the starting stock includes `base_worksheet`, `account_expanded`, `period_expanded`, and `dictionary_attached`.  
- Requires `source_rows` to be generated via `expand_store`, as observed in trajectory R05.  

**Unresolved Cases:**  
- **Alternative Expansions:** Tools like `expand_account` or `expand_period` were not used in this trajectory, so their necessity for other configurations remains untested.  
- **Prerequisite Conflicts:** If `source_rows` is already available, `expand_store` may be skipped, but this scenario is not validated here.  

**Observations:**  
- Trajectory R05’s success confirms the workflow’s validity under the given conditions.  
- The sequence avoids redundant steps (e.g., `aggregate` or `load_dictionary` were not required).  

**Caveats:**  
- This rule applies to the specific instance in R05; variations in starting stock or target outputs may require adjustments.  
- A failed publication in another trajectory could indicate missing prerequisites (e.g., unexpanded groups), but this case shows no such issues.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rules:**  
1. **Dictionary Attachment First:** `load_dictionary` must precede `index_accounts` to establish the account mapping framework.  
2. **Indexing Before Mapping:** `index_accounts` is required to create the batch index, which is a prerequisite for `map_lines` to assign reporting lines.  
3. **Final Publication:** Once `mapped_rows` is generated, `publish` must be used immediately to submit the deliverable, as delaying publication voids the candidate.  

**Applicability:**  
This sequence applies to work orders requiring `mapped_rows` as the deliverable, where the starting_stock includes `source_rows` and exposed groups (`account_expanded`, `period_expanded`, `store_expanded`). The workflow assumes the supplier has already provided the base worksheet and batch.  

**Unresolved Cases:**  
- **Alternative Orderings:** While `load_dictionary` and `index_accounts` are critical, the evidence does not rule out scenarios where intermediate inspections (`inspect`) might reorder steps. However, this trajectory validates the direct sequence as optimal.  
- **Resource Constraints:** If work units are insufficient (e.g., <4), publication cannot occur, but this is a general limitation, not a rule specific to this task.  

**Cited Evidence:**  
Trajectory R06 demonstrates success with 4 calls (`load_dictionary` → `index_accounts` → `map_lines` → `publish`), achieving a process score of 1.0. This rules out missing steps (e.g., `expand_*` tools) for this deliverable, as they are not required for `mapped_rows`.  

**Note:** This skill is provisional and applies only to the specific conditions of the recorded trajectory. Other workflows may exist under different constraints.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill:  
**Sequence of Operations for Store Totals Delivery**  
- **Rule**: To deliver `store_totals` for a work order requiring grouped totals (period, store, reporting line), perform the following in order:  
  1. **Index accounts** (`index_accounts`) to create `account_index`.  
  2. **Map lines** (`map_lines`) to generate `mapped_rows`.  
  3. **Aggregate** (`aggregate`) to produce `store_totals`.  
  4. **Publish** (`publish`) the final worksheet.  

**Applicability**:  
This sequence is valid when the starting stock includes `source_rows`, `dictionary_attached`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`). It assumes no missing prerequisites (e.g., `account_index` or `mapped_rows` are not already present).  

**Observations**:  
- The trajectory (R07) successfully completes the task in 4 calls, matching the minimum required.  
- The order of operations avoids voiding the candidate (no irreversible failures).  
- The `aggregate` step directly produces `store_totals`, aligning with the target deliverable.  

**Unresolved Cases**:  
- **Alternative Order**: If `aggregate` were performed before `map_lines`, the prerequisite `mapped_rows` would be missing, causing failure (evidence rules this out here).  
- **Missing Prerequisites**: If `index_accounts` or `map_lines` were omitted, the workflow would fail (as seen in the trajectory’s initially_missing_outputs).  
- **Resource Constraints**: The example uses 4 work units, but the total available (7) allows for flexibility in other scenarios.  

**Caveat**:  
This skill is provisional and derived from a single successful trajectory. Other workflows might require additional steps (e.g., `expand_*` tools) depending on data structure.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill:  
**Rule:** Expanding the period, account, and store groups is necessary to produce `source_rows`, which enables publication.  
**Applicability:** This applies when the required deliverable is "Deliver one original posting per row with its period, store, source account and signed amount," and the starting_stock includes `account_index` and `dictionary_attached`.  
**Unresolved Cases:**  
- **Alternative Explanation:** If additional group expansions (e.g., `period_expanded` or `store_expanded`) are required in other contexts, this rule may not generalize.  
- **Tested Possibility:** The trajectory confirms that expanding **only** `period`, `account`, and `store` groups suffices for `source_rows` availability.  
- **Ruled Out:** Expanding fewer than three groups (e.g., omitting `store_expanded`) does not produce `source_rows` (observed in `initially_missing_outputs`).  

**Citation:** Trajectory `R08` (steps 1–4) demonstrates that expanding `period`, `account`, and `store` groups, followed by `publish`, achieves the deliverable with 4 calls. The terminal outcome confirms this as optimal.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment and Publication

**Supported Rule:**  
If the required output is `dictionary_attached`, load the dictionary immediately using `load_dictionary` and then publish. This sequence ensures the deliverable is met with minimal steps, avoiding unnecessary expansions or mappings.

**Applicability:**  
This rule applies when the work order explicitly requires `dictionary_attached` as the sole deliverable, and the starting_stock already includes prerequisite outputs like `base_worksheet`, `account_expanded`, and `period_expanded`. It assumes no additional grouping or mapping is needed.

**Observations from Trajectory R09:**  
- The `load_dictionary` step directly produced the required `dictionary_attached` output, enabling successful publication.  
- The trajectory achieved the goal in 4 calls, though the minimum possible was 2 (loading and publishing). This suggests that while the core steps are sufficient, extra operations (e.g., `expand_store`) may be performed but are not required for success.  
- The evidence rules out the necessity of expansions like `expand_account` or `expand_period` in this case, as they were not part of the optimal path. However, their absence does not invalidate their potential use in other contexts.

**Unresolved Cases:**  
- If the deliverable required aggregated data (`store_totals`), additional steps like `aggregate` would be necessary. This scenario is not tested here.  
- The rule does not account for cases where multiple deliverables (e.g., `dictionary_attached` and `store_totals`) are required, necessitating a different workflow.  

**Caveat:**  
This skill is specific to the "Dictionary handoff" task in the provided trajectory. It cannot be generalized to all work orders, as other tasks may require additional processing steps.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rules**:  
1. **Dependency Chain**: To produce `mapped_rows`, the sequence `expand_account` → `index_accounts` → `expand_store` → `map_lines` is required. This chain ensures source rows are accessible, accounts are indexed, and store groups are expanded before mapping.  
2. **Publication Trigger**: `publish` is valid only after `mapped_rows` is generated, as confirmed by the terminal `task_success` and `publication_accepted` status.  
3. **Single-Use Constraints**: Operations like `expand_account` or `index_accounts` cannot be reused once applied, as their outputs (e.g., `account_expanded`, `account_index`) are consumed in subsequent steps.  

**Applicability**:  
- **Valid in**: Cases where the target deliverable is `mapped_rows` and the starting_stock includes `base_worksheet`, `period_expanded`, and `dictionary_attached`.  
- **Rules Out**: Skipping `index_accounts` (which builds the batch index) or `expand_store` (which exposes store groups) would prevent `map_lines` from accessing source rows.  

**Unresolved Cases**:  
- **Alternative Paths**: Expanding `period_expanded` (not used in this trajectory) might be optional, but its necessity depends on the specific reporting requirements.  
- **Work Unit Limits**: If work units are insufficient (e.g., <3), `map_lines` or `publish` could fail, but this is not observed in the trajectory.  

**Citation**: Trajectory R10 (synthetic) demonstrates the sequence’s efficacy, with all steps contributing to the successful publication of `mapped_rows`. This does not establish a universal rule but confirms the workflow’s validity for this instance.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Account Expansion Prerequisites

**Supported Rule:**  
Expanding an account group (`expand_account`) requires the account group to be explicitly exposed prior to invocation. This step cannot be applied if the account group is not in an exposed state, even if other prerequisites like `dictionary_attached` or `account_index` are satisfied.

**Applicability:**  
This rule applies when the worksheet contains `base_worksheet`, `dictionary_attached`, and `account_index` but lacks an exposed account group. The sequence `load_dictionary → index_accounts → expand_account` may fail if the account group is not yet exposed, as observed in trajectory R11.

**Unresolved Cases:**  
- The exact condition for exposing an account group (e.g., dependency on `expand_store`/`expand_period` or an implicit state in `base_worksheet`) remains undetermined.  
- Alternative explanations: The failure in R11 could stem from unmet dependencies (e.g., missing `source_rows` or unprocessed mappings) rather than an unexposed group.  

**Evidence:**  
- Trajectory R11 failed at `expand_account` despite having `dictionary_attached` and `account_index`. This rules out the possibility that these outputs alone suffice for expansion.  
- The voided candidate indicates a prerequisite failure, not a tool-specific error, suggesting the account group was not exposed.  

**Caveat:**  
A single failure does not confirm an "always" rule. Other trajectories may succeed with the same steps if the account group is pre-exposed.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Account Index Dependency Resolution

**Supported Rule**:  
To successfully produce `account_index`, the `load_dictionary` tool must be applied before `index_accounts`, as the latter requires the dictionary to map source accounts to supplier keys. The failure in trajectory R12 (step 4) rules out applying `index_accounts` without the dictionary attached.  

**Applicability**:  
This rule applies when the target output is `account_index` and the `load_dictionary` output is not yet present. It resolves the dependency gap identified in R12, where `index_accounts` failed due to missing prerequisites.  

**Unresolved Case**:  
The trajectory does not confirm whether `expand_account` or `expand_store` are mandatory prerequisites for `index_accounts`. While these steps were executed in R12, their necessity remains untested.  

**Alternative Explanation**:  
The failure in R12 could also stem from incomplete source data (e.g., missing `source_rows` or unexpanded groups), but the evidence explicitly attributes the void to the `index_accounts` step, implicating prerequisite absence rather than data incompleteness.  

**Citation**:  
Trajectory R12 (step 4) observes `index_accounts` voiding the candidate, confirming that the dictionary attachment is a required predecessor.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Store Expansion Requires Account Expansion

**Supported Rules:**  
- **Rule 1:** Expanding the store group (`expand_store`) must be preceded by expanding the account group (`expand_account`).  
- **Rule 2:** The `expand_store` operation is irreversible and voids the candidate if prerequisites (e.g., `account_expanded`) are missing.  

**Applicability:**  
This rule applies when the target output is `store_expanded`, and the worksheet lacks `account_expanded` or related dependencies. The trajectory (R13) demonstrates that attempting `expand_store` without prior account expansion leads to a failure (`candidate_void`).  

**Unresolved Cases:**  
- **Alternative Explanation:** The failure might stem from missing intermediate steps like `index_accounts` or `map_lines`, not just account expansion.  
- **Untested Possibility:** Could `expand_period` precede `expand_store` without requiring `expand_account`? The trajectory’s failure does not confirm or refute this.  

**Observations:**  
- **Evidence Rules Out:** Direct `expand_store` without `account_expanded` (step 4 in R13).  
- **Unproven:** The necessity of `expand_account` versus other steps (e.g., `index_accounts`) for `expand_store`.  

**Caveat:** A single trajectory cannot confirm an "always" rule. Further testing with varying tool orders is required.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Avoid Redundant Dictionary Loading

**Supported Rule:**  
If the `dictionary_attached` output is already present in `available_outputs`, applying `load_dictionary` will void the candidate. This is evidenced by trajectory **R14**, where `load_dictionary` was called after `dictionary_attached` was already in the initial `starting_stock`, resulting in a candidate void and task failure.

**Applicability:**  
This rule applies when the worksheet already contains `dictionary_attached` (either via starting stock or prior processing). It is critical to check `available_outputs` before invoking `load_dictionary` to prevent irreversible failures.

**Unresolved Cases:**  
- **Untested Possibility:** If `dictionary_attached` is not present in `starting_stock` or `available_outputs`, `load_dictionary` might be necessary. However, this scenario is not observed in the provided trajectory.  
- **Order Dependency:** The sequence of operations (e.g., expanding groups before loading the dictionary) may influence outcomes, but no conclusive evidence is provided to establish a general rule.

**Observations:**  
- **Ruled Out:** `load_dictionary` cannot be safely applied when `dictionary_attached` is already available.  
- **Preserved Alternative:** In cases where `dictionary_attached` is absent, `load_dictionary` may still be required, though this requires further validation.  

**Note:** This skill is derived from a single trajectory and does not establish a universal "always" or "never" rule.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Store Group Expansion as a Prerequisite for Mapping and Aggregation**

**Supported Rules:**  
1. **Expand Store Group First:** To generate `store_totals`, the `store_expanded` output must be created before invoking `map_lines`. This is inferred from the trajectory's failure when `map_lines` was called without `store_expanded`, which is a prerequisite for mapping data to reporting lines.  
2. **Sequential Dependency Chain:** The workflow requires `expand_store` → `map_lines` → `aggregate` to produce `store_totals`. The failure in trajectory R15 (step 4) confirms that skipping `expand_store` invalidated the mapping step, as `map_lines` could not access necessary source data.  

**Applicability:**  
- **Valid in Cases Where Store Group is Closed:** If the worksheet lacks `store_expanded` (e.g., due to unexpanded groups), `map_lines` will fail. This rule applies to tasks requiring per-store totals.  
- **Untested Possibility:** Could `store_expanded` be generated implicitly from `base_worksheet` without explicit expansion? The evidence does not confirm this, as the trajectory’s failure suggests explicit expansion is required.  

**Unresolved Cases:**  
- **Missing Source Rows:** The trajectory’s `map_lines` failure may also depend on `source_rows` being available. While `source_rows` are not explicitly listed in starting_stock, their absence could invalidate mapping. This remains untested.  
- **Alternative Path:** Could `aggregate` bypass `map_lines` if data is already structured? The trajectory’s failure rules out this possibility for this instance.  

**Citation:**  
- Trajectory R15’s failure (step 4) confirms that `map_lines` requires `store_expanded`, which was not created. This aligns with the rule that `expand_store` must precede `map_lines`.  

**Note:** A single example (R15) does not establish a universal rule. Other instances may vary based on worksheet structure or tool availability.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Prerequisite Dependency for `map_lines`**

**Supported Rule:**  
The operation `map_lines` requires the presence of `account_index` as a prerequisite. Failure to generate `account_index` before invoking `map_lines` results in a void candidate and task termination.

**Applicability:**  
This rule applies when the target deliverable involves mapping original postings to reporting lines (`mapped_rows`), and the workflow includes `map_lines` as a step. It is critical to ensure `account_index` is created via `index_accounts` prior to `map_lines`.

**Observations from Trajectory R16:**  
- The `map_lines` step failed with a `candidate_void` status, directly linked to the absence of `account_index` in the available outputs.  
- The initial missing outputs included `account_index`, and no step in the trajectory called `index_accounts` before `map_lines`.  
- The failure demonstrates that `map_lines` cannot proceed without `account_index`, ruling out the possibility of using `map_lines` independently of `index_accounts`.

**Unresolved Cases:**  
- **Untested Possibility:** Could `map_lines` function without `account_index` if other outputs (e.g., `dictionary_attached`, `source_rows`) are present?  
- **Evidence Rules Out:** The explicit failure in R16 confirms that `account_index` is a mandatory prerequisite for `map_lines`.  

**Alternative Explanations:**  
- The failure might also depend on other unobserved prerequisites (e.g., `expand_account` or `expand_period`), but the trajectory’s structure isolates `account_index` as the direct cause.  
- The order of operations (e.g., `expand_store` before `index_accounts`) may influence success, but this requires further testing.  

**Caveat:**  
This rule is provisional and applies to the observed context. A single example cannot confirm universal applicability, but it aligns with the tool’s documented dependencies.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**Rule:** After successfully creating an `account_index`, the next required step is to perform `map_lines` to assign reporting lines to source accounts.  
**Applicability:** This rule applies when the target deliverable is `mapped_rows` and the `source_rows` and `dictionary_attached` are already available in the starting stock.  
**Unresolved Case:** The trajectory's attempt to use `aggregate` prematurely (before `map_lines`) was voided, ruling out the possibility that `aggregate` is a prerequisite for `map_lines` in this context. However, the necessity of `expand_*` tools (e.g., `expand_store`) remains untested, as they were not used in the failed sequence.  

**Observations:**  
- The `index_accounts` step (step 2) produced `account_index`, a prerequisite for `map_lines`.  
- The failed `aggregate` step (step 4) suggests that `aggregate` is not a required predecessor to `map_lines` in this workflow.  
- The terminal failure confirms that the sequence `index_accounts → map_lines → publish` is the correct path, but the trajectory deviated by attempting `aggregate` prematurely.  

**Alternative Explanations:**  
1. The `expand_*` tools might still be required for grouping data, but their absence in the trajectory does not invalidate the `map_lines` dependency.  
2. The `aggregate` tool could be necessary for a different deliverable (e.g., `store_totals`), but the task explicitly requires `mapped_rows`.  

**Citation:** Trajectory R17 (step 4) voids the `aggregate` attempt, confirming that `map_lines` is the critical step after `index_accounts`.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: **Store Expansion is Required for Publication**

**Supported Rule:**  
To satisfy the deliverable `store_expanded`, the `expand_store` tool must be executed. This is necessary because the terminal outcome explicitly rules out publication without this output, even if other expansions (e.g., `account_expanded`, `period_expanded`) are completed.  

**Applicability:**  
This rule applies when the target deliverable explicitly requires `store_expanded` (as in this instance). It is conditional on the absence of prior completion of `store_expanded` in the worksheet.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `store_expanded` be derived indirectly via `aggregate` or `map_lines`?  
  - **Evidence Rules Out:** The terminal outcome confirms publication failed despite `account_expanded` and `period_expanded` being present, implying `store_expanded` is a direct prerequisite.  
- **Alternative Explanation:** If `store_expanded` were already present in `starting_stock`, this rule would not apply. However, the initial state explicitly lists `store_expanded` as initially missing.  

**Citation:**  
Trajectory R18 (step 4) shows publication rejection due to missing `store_expanded`, confirming its necessity. The sequence of steps (expanding account/period but not store) highlights the critical gap.  

**Limitation:**  
This rule is instance-specific. A single example cannot confirm that `expand_store` is always required for all deliverables involving store keys.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill:  
**Rule:** Publishing requires the presence of the required output (`account_index`) and all prerequisites must be fulfilled before attempting publication.  
**Applicability:** This rule applies when the target deliverable is a specific output (e.g., `account_index`) that depends on intermediate steps (e.g., `index_accounts`).  
**Unresolved Cases:** If the `account_index` is missing, publication will fail unless the missing tool (e.g., `index_accounts`) is executed first.  

### Observations:  
- **Trajectory R19** failed because `account_index` was not generated before `publish` was called.  
- The initial `inspect` step confirmed `account_index` was not in `available_outputs`, but the workflow proceeded to `publish` (step 4), leading to rejection.  
- **Untested Possibility:** The absence of `dictionary_attached` or `mapped_rows` might also affect publication, but the terminal feedback explicitly attributes failure to missing `account_index`.  
- **Evidence Rules Out:** The trajectory’s failure was directly tied to the missing `account_index`, not other outputs like `dictionary_attached` or `mapped_rows`.  

### Alternative Explanations:  
1. **Missing Tool Execution:** The `index_accounts` tool was not called, preventing `account_index` from being produced.  
2. **Incorrect Order:** Expanding groups (e.g., `expand_store`) might be necessary prerequisites, but they alone do not fulfill the deliverable.  
3. **Resource Constraints:** The `work_units` (6 remaining) and `remaining_calls` (5) suggest the workflow could have proceeded further if the error was detected earlier.  

This skill emphasizes verifying required outputs via `inspect` before `publish`, ensuring all dependencies (e.g., `index_accounts`) are executed.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Expanding the Store Generates Source Rows, but Subsequent Steps May Interfere**

#### **Supported Rules**  
1. **Expand the store (`expand_store`)** is required to generate `source_rows`, which is a critical output for the deliverable.  
   - **Applicability**: When the deliverable requires `source_rows` and the starting stock does not include it.  
   - **Observation**: In trajectory R20, `source_rows` appeared in the available outputs after `expand_store` (step 3), suggesting it is a byproduct of this tool.  

2. **Order of operations matters**: Steps like `map_lines` or `aggregate` may overwrite or remove `source_rows` if performed after `expand_store`.  
   - **Applicability**: When `source_rows` is a prerequisite for publication but is not explicitly preserved.  
   - **Observation**: In R20, `source_rows` was present after step 3 but disappeared by step 4 (after `map_lines`), leading to a failed publication.  

3. **Publication requires all required outputs**: The deliverable (`source_rows`) must remain unaltered and available at the time of `publish`.  
   - **Applicability**: When tools like `map_lines` or `aggregate` are used after `source_rows` is generated.  
   - **Observation**: R20’s publication failed because `source_rows` was no longer available after `map_lines` and `aggregate` were applied.  

#### **Unresolved Cases**  
- **Ambiguity in tool dependencies**: The tool `expand_store` is listed as producing `store_expanded`, but `source_rows` appears in its output list. This discrepancy may indicate an error in the tool description or trajectory data.  
- **Untested possibility**: Could `source_rows` be generated by another tool (e.g., `map_lines`) or through a different sequence of operations? The evidence does not confirm or rule this out.  

#### **Caveats**  
- A single trajectory (R20) cannot establish an "always" or "never" rule.  
- Alternative explanations (e.g., `source_rows` being a starting stock item) are not ruled out but are inconsistent with the initial setup.  

#### **Recommendation**  
Prioritize `expand_store` to generate `source_rows` early in the workflow, and avoid steps that may overwrite it unless explicitly needed for the deliverable. Verify tool dependencies and output persistence before finalizing publication.
</trajectory_skill>