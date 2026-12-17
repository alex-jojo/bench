<trajectory_skill id="R01">


### Provisional Skill: **Materialize Required Group via Expansion**

**Supported Rules:**  
1. **Expansion Necessity:** If the required output (e.g., `period_expanded`) is not listed in `available_outputs`, expand the corresponding group (e.g., `expand_period`) to generate it.  
   - *Applicability:* When the target deliverable explicitly requires a grouped output (e.g., `period_expanded`), and the base worksheet lacks it.  
   - *Observation:* In trajectory R01, `period_expanded` was missing initially, necessitating `expand_period` to fulfill the "hand off the worksheet with the period key materialized" requirement.  

2. **Validation Before Publication:** Confirm the required output is available via `inspect` before publishing.  
   - *Applicability:* To ensure the worksheet meets the deliverable criteria.  
   - *Observation:* Trajectory R01 included an intermediate `inspect` after `expand_period`, verifying `period_expanded` was available before proceeding to `publish`.  

**Unresolved Cases:**  
- **Alternative Group Dependencies:** If multiple groups (e.g., `store_expanded`, `account_expanded`) are required, the order of expansion may affect efficiency. Trajectory R01 only required `period_expanded`, so this case remains untested.  
- **Redundant Inspections:** The trajectory included an extra `inspect` step, which may not be optimal. While the terminal outcome accepted the submission, the minimum calls (2) suggest a more direct path exists (e.g., `expand_period` → `publish` without intermediate inspection).  

**Citations:**  
- Trajectory R01: `expand_period` directly generated `period_expanded`, which was validated via `inspect` before `publish`.  
- Terminal feedback: `period_expanded` was the sole new required output, confirming expansion was sufficient.  

**Note:** This skill applies to scenarios where the deliverable explicitly requires a single group expansion. For multi-group dependencies or nested expansions, further testing is needed.
</trajectory_skill>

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

<trajectory_skill id="R03">


### Provisional Skill:  
**Rule**: When the target output is `account_expanded` and the required deliverable involves materializing original source account codes, use the `expand_account` tool directly.  
**Applicability**: This rule applies when the worksheet lacks `account_expanded` and the task requires exposing account group details without dependencies on other expansions (e.g., `period_expanded` or `store_expanded`).  
**Unresolved Cases**:  
- **Untested Possibility**: Could `index_accounts` or `map_lines` indirectly enable `account_expanded` in alternative workflows?  
- **Evidence Rules Out**: No tool other than `expand_account` produces `account_expanded` (per tool descriptions), and the trajectory confirms `expand_account` suffices here.  
**Observations**:  
- Trajectory **R03** demonstrates that `expand_account` (Step 3) generates `account_expanded`, which meets the target.  
- Publishing immediately after `expand_account` (Step 4) succeeds, indicating `account_expanded` alone satisfies the deliverable.  
**Limitation**: A single example cannot confirm this rule applies universally; other workflows may require additional steps (e.g., `load_dictionary` or `map_lines`).
</trajectory_skill>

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

<trajectory_skill id="R09">


### Provisional Skill: Account Index Generation via Expansion and Indexing  
**Supported Rule**: To produce the `account_index` output, **expand the account group** (`expand_account`) **before** using `index_accounts`. Publishing is valid **only after** `account_index` is available.  
**Applicability**: This sequence applies when the target deliverable is `account_index`, and the starting_stock includes `base_worksheet`, `period_expanded`, and `store_expanded` (but not `account_expanded`).  
**Unresolved Cases**:  
- **Alternative**: If `account_expanded` is already present in starting_stock, `expand_account` may be skipped.  
- **Untested Possibility**: Could `index_accounts` succeed without `expand_account` in other configurations? The evidence here rules this out, as `expand_account` was necessary to generate `account_expanded`, a prerequisite for `index_accounts`.  
**Observations**:  
- Trajectory R09 confirms `expand_account` → `index_accounts` → `publish` completes the task in 3 steps (with 1 inspection).  
- The `account_index` was valid for publication, as confirmed by `task_success: true`.  
- Other expansions (e.g., `period_expanded`, `store_expanded`) were not required here, suggesting dependency specificity.  

**Caveat**: This rule is tied to the instance’s starting_stock and deliverable. Generalization requires validation in cases where `account_expanded` is pre-existing or additional expansions are needed.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Reporting-Line Mapping  
**Supported Rules:**  
1. **Expand Store First:** `expand_store` must precede `load_dictionary` and other expansions to unlock grouping layers.  
2. **Dictionary Attachment Required:** `load_dictionary` is necessary to enable `map_lines`, as evidenced by the availability of `dictionary_attached` before mapping.  
3. **Account Expansion Dependency:** `expand_account` must occur before `map_lines` to generate `account_expanded`, which is a prerequisite for mapping.  
4. **Publish Only After Mapping:** `publish` requires `mapped_rows` as the final output, validated by the accepted publication in the terminal state.  

**Applicability:**  
This sequence applies when the deliverable requires `mapped_rows` and the starting stock includes `base_worksheet`, `period_expanded`, and `account_index`. It assumes no missing prerequisites (e.g., unexpanded groups or unattached dictionaries).  

**Unresolved Cases:**  
- **Alternative Orders:** Could `expand_period` or `expand_store` be reordered without failure? The evidence does not test this.  
- **Skipped Steps:** What if `load_dictionary` is omitted? The trajectory’s success rules this out for the given conditions.  
- **Resource Constraints:** The trajectory uses 5 calls (minimum), but work units (7 → 3) suggest no resource exhaustion, leaving untested scenarios with fewer units.  

**Cited Evidence:**  
Trajectory `R10` (synthetic) demonstrates success with the sequence: `expand_store` → `load_dictionary` → `expand_account` → `map_lines` → `publish`. The terminal state confirms `mapped_rows` meets the target, and publication is accepted.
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

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Dependency  
**Supported Rule**: Loading the `dictionary_attached` output requires prerequisite steps to be completed before attempting the `load_dictionary` tool.  
**Applicability**: This rule applies when the `load_dictionary` tool fails irreversibly, as observed in trajectory R12. The failure suggests missing prerequisites (e.g., unprocessed account indexing or unexpanded groups) or missing inputs (e.g., the dictionary file itself).  
**Unresolved Cases**:  
- **Untested Possibility**: The dictionary might require additional preprocessing (e.g., validation) before attachment.  
- **Ruled Out**: The failure in R12 invalidates the hypothesis that `load_dictionary` can succeed without prior expansion of account/store groups or completion of `index_accounts`.  
**Alternative Explanations**:  
1. The dictionary file was not supplied in `starting_stock`, making `load_dictionary` infeasible.  
2. The `load_dictionary` tool depends on an unlisted prerequisite (e.g., a specific account format).  
**Observation Cite**: Trajectory R12's `load_dictionary` step resulted in an irreversible failure, confirming that missing dependencies or inputs can void the candidate.  

This skill emphasizes the necessity of verifying prerequisite outputs (e.g., `account_expanded`, `index_accounts`) before attempting `load_dictionary`, while preserving ambiguity around unobserved edge cases.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Account Expansion Dependency and Failure Conditions

**Supported Rules:**  
1. **Necessity of Account Expansion:** The `expand_account` tool is critical for producing the required output `account_expanded`, which is explicitly mandated by the work order.  
2. **Prerequisite Sensitivity:** Attempting `expand_account` without prior steps (e.g., `load_dictionary`) may result in failure, as the tool's execution depends on unmet prerequisites.  
3. **Irreversible Failure Consequences:** If `expand_account` is applied after being previously executed (by the supplier or during the order), it triggers a `candidate_void` error, terminating the order.  

**Applicability:**  
- This rule applies when the work order requires `account_expanded` and the `expand_account` tool is used.  
- It is relevant in scenarios where the `account_index` (starting_stock) is present but `account_expanded` is not yet generated.  

**Unresolved Cases:**  
- **Untested Possibility:** The failure in trajectory R13 may stem from missing the `load_dictionary` step, which is a prerequisite for `expand_account` (as implied by the tool's dependency on the dictionary). However, this is not explicitly confirmed in the trajectory.  
- **Ruled Out:** The failure is not due to `expand_account` being redundantly applied (since `account_expanded` was not in the starting_stock).  

**Alternative Explanations:**  
- The failure could result from an unmet prerequisite (e.g., missing dictionary attachment) or an irreversible conflict (e.g., prior execution of `expand_account`). The trajectory does not resolve this ambiguity.  

**Caveat:**  
A single instance (R13) cannot establish universal rules. The failure may depend on context-specific prerequisites or ordering constraints not captured in this example.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Avoid Redundant Indexing When `account_index` is Already Present

**Supported Rules:**  
1. **Redundancy Check:** If `account_index` is already in `starting_stock` or available via prior operations, applying `index_accounts` will void the candidate. This is evidenced by trajectory R14, where `index_accounts` caused a candidate void despite `account_index` being in the initial `starting_stock`.  
2. **Order of Operations:** Expanding groups (e.g., `expand_period`, `expand_store`, `expand_account`) should precede mapping or aggregation. The failure in R14 suggests missing steps like expanding accounts or stores, which could be prerequisites for `map_lines` or `aggregate`.  

**Applicability:**  
- **Rules Out:** Reapplying `index_accounts` when `account_index` exists.  
- **Unresolved Cases:** The trajectory does not confirm whether expanding other groups (e.g., `store_expanded`, `account_expanded`) or mapping lines (`map_lines`) were necessary. These could be alternative explanations for incomplete processing.  

**Caveats:**  
- A single failure (R14) does not establish an "always" rule. For example, `index_accounts` might still be required if `account_index` is not preloaded.  
- The sequence `expand_period → index_accounts` was invalid, but other sequences (e.g., `expand_account → map_lines`) remain untested.  

**Citation:** Trajectory R14 (step 4) rules out reapplying `index_accounts` when `account_index` is already available.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Dictionary Loading Precedes Mapping, but Source Rows Are Critical**

**Supported Rules:**  
1. **Load Dictionary Before Mapping:** The `load_dictionary` tool must be executed before `map_lines` to ensure the account dictionary is attached, as evidenced by the trajectory's step 2 (successful `load_dictionary`) preceding the failed `map_lines` attempt.  
2. **Source Rows Are a Prerequisite for Mapping:** The failure of `map_lines` (step 4) with `candidate_void` indicates that `source_rows` (not listed in `starting_stock` or available outputs) are missing, rendering mapping impossible. This rules out the possibility of completing `map_lines` without `source_rows`.  

**Applicability:**  
- **Required when** `map_lines` is needed to produce `mapped_rows` for subsequent aggregation.  
- **Excludes** scenarios where `source_rows` are absent, as this trajectory demonstrates.  

**Unresolved Cases:**  
- **Alternative Explanation:** Could `map_lines` fail due to untested prerequisites like incomplete `account_index`? In this case, `account_index` was present in `starting_stock`, so the failure is attributed to missing `source_rows`.  

**Citation:**  
- Trajectory **R15** (step 4) confirms `map_lines` failure due to missing `source_rows`, invalidating the possibility of successful mapping without it.  
- The sequence of `load_dictionary` (step 2) before `map_lines` (step 4) establishes the necessity of dictionary attachment but does not address `source_rows`.  

**Limitation:**  
This skill does not resolve whether other unlisted prerequisites (e.g., `period_expanded` or `store_expanded`) could also cause mapping failures, as they were present in `starting_stock`.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Mapping Lines Requires Preceding Account Indexing and Source Rows**

**Supported Rules:**  
1. **Sequence Dependency:** `expand_account` → `index_accounts` → `map_lines` is a necessary sequence to ensure prerequisites for mapping.  
   - *Applicability:* When `map_lines` fails, check if `account_index` and `source_rows` are available.  
   - *Observation:* In trajectory R16, `map_lines` failed after `index_accounts` (step 3) and `source_rows` (step 2) were present. This rules out missing `source_rows` as the cause.  

2. **Void Risk:** Attempting `map_lines` without a valid `account_index` or `source_rows` voids the candidate.  
   - *Applicability:* If `map_lines` fails, verify that `account_index` was successfully created and `source_rows` exist.  
   - *Observation:* R16’s failure occurred despite these prerequisites, indicating untested factors (e.g., data alignment, tool-specific constraints).  

**Unresolved Cases:**  
- **Untested Possibility:** `map_lines` may fail due to unobserved dependencies (e.g., missing intermediate outputs like `dictionary_attached` or `period_expanded`).  
- **Ruled Out:** The failure in R16 was not caused by missing `source_rows` or `account_index`, as both were present.  

**Alternative Explanations:**  
- The failure could stem from a tool-specific error (e.g., `map_lines` requires additional parameters not documented).  
- The order of operations might matter (e.g., `load_dictionary` or `expand_period` could be prerequisites).  

**Note:** A single failure does not confirm or deny broader rules. This skill applies to cases where `map_lines` is attempted after `index_accounts` and `source_rows`, but further validation is required.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**"Load the dictionary first, then perform mapping to generate `mapped_rows` before attempting aggregation. Aggregate cannot be done without `mapped_rows`, as it leads to candidate voiding."**  

### Observations:  
1. **Necessity of `load_dictionary`**: The trajectory successfully attaches the dictionary (`dictionary_attached`) before attempting further steps, establishing it as a prerequisite for subsequent operations.  
2. **Failure of `aggregate`**: The `aggregate` tool was applied prematurely, resulting in a `candidate_void` error. This rules out using `aggregate` before `mapped_rows` is available.  
3. **Missing `map_lines`**: The required output `mapped_rows` was never generated, indicating that `map_lines` (which produces it) was omitted. This suggests `map_lines` is a critical missing step for the deliverable.  

### Unresolved Cases:  
- **Order of operations**: While `load_dictionary` is confirmed as a prerequisite, the exact sequence of steps (e.g., `map_lines` before `aggregate`) remains untested.  
- **Alternative paths**: The trajectory does not explore whether `expand_*` tools or `index_accounts` might interact differently with `map_lines` or `aggregate`.  

### Applicability:  
This skill applies to work orders requiring `mapped_rows` as a deliverable, where `aggregate` depends on it. It does **not** apply to scenarios where `aggregate` is used independently of `mapped_rows` or where `map_lines` is unnecessary.  

### Cited Evidence:  
- **Trajectory R17**: `aggregate` failed due to missing `mapped_rows` (step 4).  
- **Tool dependencies**: `aggregate` produces `store_totals`, which requires `mapped_rows` as a prerequisite.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Account Expansion Requirement for Handoff**

**Supported Rule:**  
To satisfy the "account_expanded" requirement in the target deliverable, the `expand_account` tool must be executed **before** publication. This is inferred from the trajectory where omitting `expand_account` resulted in a publication rejection due to missing outputs.

**Applicability:**  
This rule applies when the required output explicitly includes `account_expanded` and the starting stock does not already contain it. The trajectory demonstrates that `expand_account` is the sole tool producing this output, making it a necessary step.

**Unresolved Cases:**  
- **Alternative Path:** If `account_expanded` could be derived indirectly (e.g., via aggregation or mapping), this rule might not apply. However, the evidence here rules out such possibilities, as the trajectory’s failure explicitly links the missing output to the absence of `expand_account`.  
- **Tool Order Flexibility:** While the trajectory failed due to missing `expand_account`, other tool orders (e.g., `expand_account` before `expand_period`/`expand_store`) might still succeed. The rule does not dictate order but emphasizes the necessity of `expand_account`.

**Citation:**  
Trajectory **R18** (step 4) shows that publication failed due to missing `account_expanded`, which was not generated because `expand_account` was not called. This confirms that `expand_account` is required for the deliverable.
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