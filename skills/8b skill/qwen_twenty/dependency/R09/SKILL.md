<trajectory_skill id="R01">


### Skill: Direct Store Expansion for Required Output  
**Rule**: If the required output is `store_expanded` and no other grouping expansions (e.g., `account_expanded`, `period_expanded`) are explicitly needed, expand the store directly using `expand_store`. This avoids unnecessary steps and meets the deliverable with minimal calls.  

**Applicability**: Valid when the target output is `store_expanded` and the worksheet already contains the base batch (`base_worksheet`). Requires confirmation via `inspect` that `store_expanded` is not already present.  

**Unresolved Cases**:  
- **Alternative Paths**: If additional outputs like `mapped_rows` or `store_totals` are implicitly required (e.g., for downstream aggregation), this trajectory would fail. However, the evidence here rules out such dependencies since publication succeeded without them.  
- **Voided Candidates**: If `expand_store` were already performed by the supplier, this step would void the candidate. The trajectory avoids this by ensuring `expand_store` is the first action.  

**Cited Evidence**:  
- **Trajectory R01**: Successfully achieved `store_expanded` via `expand_store` alone, published without further steps.  
- **Observation**: The `inspect` steps confirmed `store_expanded` was available post-expansion, validating its sufficiency for the task.  

**Note**: This rule does not preclude scenarios requiring additional expansions or mappings. It only establishes that `expand_store` is sufficient in this specific case.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill:  
**When the required output is `period_expanded`, expanding the period group (`expand_period`) is necessary to materialize the period key before publication.**  

---

### Observations & Applicability:  
1. **Established by Trajectory R02**:  
   - The trajectory successfully achieved the target by expanding the period group (`expand_period`) and publishing the worksheet. This directly materialized the `period_expanded` output, which was the required deliverable.  
   - The `expand_period` tool produced `period_expanded`, confirming it as the correct step for this specific requirement.  

2. **Untested Possibilities**:  
   - **Alternative Path**: Could other tools (e.g., `expand_store`, `expand_account`) indirectly enable `period_expanded`? The evidence rules this out, as each expand tool produces a distinct output, and `period_expanded` is explicitly tied to `expand_period`.  
   - **Skipped Steps**: The trajectory skipped tools like `load_dictionary` or `map_lines`, which were not required for this task. This highlights that not all tools are universally necessary—only those directly tied to the required output.  

3. **Unresolved Cases**:  
   - **Generalization**: This skill applies specifically to scenarios where `period_expanded` is the target. It does not establish a universal rule for all expand operations.  
   - **Dependencies**: The success of `expand_period` relied on the initial presence of `account_index` and `base_worksheet` in `starting_stock`, which may not hold in other contexts.  

---

### Rule Preservation:  
- **Supported Rule**: If `period_expanded` is required, `expand_period` must be applied before publication.  
- **Excluded Rule**: `expand_period` is not required for outputs like `store_expanded` or `account_expanded`.  
- **Limitation**: A single example (R02) does not confirm this rule applies universally; it only validates it for this instance.  

---

### Citation:  
- **Trajectory**: R02 (synthetic, actual_configurable_CPU_backend_reference_execution).  
- **Key Observations**:  
  - `expand_period` produced `period_expanded` (step 3).  
  - Publication succeeded after `period_expanded` was available (step 4).  
  - No irreversible failures or voided candidates occurred.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: Expand Account for Required Output  
**Rule**: If the required output is `account_expanded`, apply the `expand_account` tool directly.  
**Applicability**: Valid when the worksheet lacks `account_expanded` and the task necessitates materializing source account codes.  
**Observations**:  
- Trajectory **R03** confirms `expand_account` produces `account_expanded` (step 3), which was critical for meeting the deliverable.  
- The tool’s output (`account_expanded`) aligns with the work order’s explicit requirement.  
- No other tool in the interface generates `account_expanded`, ruling out alternative paths.  

**Unresolved Cases**:  
- If `account_expanded` were not required, other expansions (e.g., `store_expanded`) might suffice, but this case is irrelevant here.  
- A failed `expand_account` (e.g., due to missing prerequisites) would void the candidate, but this was not observed.  

**Caveat**: This rule applies specifically to the "Account handoff" task. Other workflows may require different steps.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Dictionary Attachment and Publication  
**Rule:** If the required output is `dictionary_attached` and the worksheet already contains the supplier's batch (`base_worksheet`) and an `account_index`, then **load the dictionary** (`load_dictionary`) to fulfill the requirement. Once `dictionary_attached` is confirmed, **publish** the worksheet directly without additional processing steps.  

**Applicability:**  
- **Supported by Trajectory R04:** The trajectory shows that loading the dictionary (`load_dictionary`) produced the required `dictionary_attached` output, enabling successful publication (`publish`) with no further steps needed.  
- **Observations:** The initial `starting_stock` included `base_worksheet` and `account_index`, which are prerequisites for `load_dictionary`. After attaching the dictionary, publication was accepted without errors.  

**Unresolved Cases:**  
- **Alternative Explanations:** Other workflows might require intermediate steps (e.g., expanding groups or mapping lines) if additional outputs like `mapped_rows` or `store_totals` were needed. However, this trajectory does not involve such steps, so their necessity remains untested.  
- **Edge Cases:** If the `account_index` were missing, `load_dictionary` might fail or require prior operations (e.g., `index_accounts`). This scenario is not explored in the provided evidence.  

**Caveat:** This rule applies specifically to the "Dictionary handoff" task with the given starting conditions. It does not generalize to all work orders requiring `dictionary_attached`, as other workflows might involve additional dependencies.  

**Cited Evidence:** Trajectory `R04` (steps 2–4) confirms that `load_dictionary` and `publish` suffice for this instance.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill:  
**"For delivering mapped_rows, load the dictionary, expand the account group, and map lines in sequence before publishing."**  

#### Observations Establish:  
1. **Necessity of `load_dictionary`**: The trajectory successfully produces `dictionary_attached` (step 1), which is a prerequisite for mapping operations. Skipping this step would void the candidate (per tool constraints).  
2. **Role of `expand_account`**: The `account_expanded` output (step 2) is generated before `map_lines`, aligning with the requirement to open exposed groups before processing. This step is critical for accessing source rows.  
3. **Direct Mapping to `mapped_rows`**: The `map_lines` tool (step 3) directly produces the required output (`mapped_rows`) without needing intermediate aggregation or expansion of other groups (e.g., `store_expanded` or `period_expanded`), which are already present in `starting_stock`.  
4. **Publication Validity**: The final `publish` step is accepted (terminal `task_success`), confirming that `mapped_rows` meets the deliverable criteria.  

#### Ruled-Out Possibilities:  
- **Skipping `load_dictionary`**: The trajectory’s success depends on `dictionary_attached` being available. Without it, `map_lines` would fail (as per tool constraints).  
- **Unnecessary Aggregation**: `aggregate` is not used, ruling out the need for `store_totals` in this case. The deliverable does not require summarization.  

#### Unresolved Cases:  
- **Alternative Tool Orders**: While the trajectory uses `expand_account` before `map_lines`, other valid sequences (e.g., expanding `store` or `period` first) might exist if additional outputs were required. However, this instance does not test such scenarios.  
- **Redundant Expansions**: The presence of `store_expanded` and `period_expanded` in `starting_stock` suggests they may not be strictly necessary here, but their inclusion does not invalidate the workflow.  

#### Applicability:  
This skill applies to work orders requiring `mapped_rows` as the deliverable, where `starting_stock` includes `account_index`, `period_expanded`, and `store_expanded`. It assumes the dictionary is externally provided and that account expansion is mandatory for mapping.  

#### Cited Evidence:  
- Trajectory **R05** (ID: `ledger-r09-training-05`) demonstrates the optimal 4-step sequence with no failures.  
- Terminal feedback confirms `correct_submission` and `success_and_optimal`, validating the skill’s efficacy in this context.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Mapping Requires Indexing and Dictionary Attachment  

**Supported Rule**:  
To produce `mapped_rows` for the target "Reporting-line detail," the sequence **`index_accounts` → `load_dictionary` → `map_lines`** must be executed in that order. This ensures prerequisites (`account_index` and `dictionary_attached`) are available before `map_lines` can generate `mapped_rows`.  

**Applicability**:  
This rule applies when the deliverable requires assigning reporting lines to source accounts (`mapped_rows`) and the worksheet already contains `source_rows`, `account_expanded`, `period_expanded`, and `store_expanded`.  

**Unresolved Cases**:  
- If `account_index` or `dictionary_attached` is already present, `index_accounts` or `load_dictionary` could be skipped, but this trajectory shows they are required here.  
- Alternative workflows might reorder steps (e.g., expand groups before indexing), but this example rules out skipping `index_accounts` or `load_dictionary` for `map_lines`.  

**Observations**:  
- Trajectory **R06** successfully achieves `mapped_rows` via the sequence above, validated by the terminal `task_success` and `publication_accepted`.  
- Missing `account_index` or `dictionary_attached` would void the candidate (per tool constraints), confirming their necessity.  

**Caveat**:  
This sequence is optimal for this instance but does not generalize to all scenarios (e.g., workflows with pre-existing indexes or dictionaries).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill:  
**Sequence of Operations for Delivering Store Totals**  
- **Required Order**: `load_dictionary` → `map_lines` → `aggregate` → `publish`  
- **Applicability**: When the target output is `store_totals`, and the starting stock includes `source_rows`, `account_expanded`, `period_expanded`, `store_expanded`, and `account_index`.  
- **Observations**:  
  - `load_dictionary` (Step 1) attaches the account dictionary, enabling subsequent mapping.  
  - `map_lines` (Step 2) assigns reporting lines to postings, producing `mapped_rows`.  
  - `aggregate` (Step 3) generates `store_totals` using grouping keys (period, store, reporting line).  
  - `publish` (Step 4) submits the completed worksheet, validated by the presence of all required outputs.  
- **Unresolved Cases**:  
  - If `dictionary_attached` is missing, `map_lines` fails (not tested here).  
  - If `mapped_rows` is absent, `aggregate` cannot proceed (evidence rules out this scenario in this trajectory).  
- **Citation**: Trajectory `R07` (success, 4 calls, optimal efficiency).  

**Note**: This sequence is validated for this instance but does not generalize to all cases. Alternative paths (e.g., reordering expansions) may exist but are not tested here.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill:  
**When the target requires `source_rows` and the worksheet contains `account_index` and `dictionary_attached`, expanding the account group (`expand_account`) produces `source_rows` as a side effect.**  

---

### Observations & Applicability:  
1. **Established via Trajectory R08**:  
   - After `expand_account` (Step 3), `source_rows` appears in `available_outputs`, fulfilling the work order's required output.  
   - The publication step (Step 4) succeeds, confirming `source_rows` meets the delivery criteria.  
   - This implies `expand_account` indirectly generates `source_rows` when `account_index` and `dictionary_attached` are present.  

2. **Untested Possibility**:  
   - The tool `expand_account` is described as producing `account_expanded`, not `source_rows`. This discrepancy suggests the skill relies on an implicit dependency or unlisted workflow.  
   - Without explicit tool documentation, this could be a contextual shortcut or an unvalidated assumption.  

3. **Ruled Out Cases**:  
   - **`map_lines`** (which produces `mapped_rows`) is not used in this trajectory, and `source_rows` is directly available post-`expand_account`, ruling out a need for mapping.  
   - **`index_accounts`** is not called, but `account_index` is in `starting_stock`, so its absence does not invalidate the skill.  

---

### Alternative Explanations:  
- **Tool Description Gap**: `expand_account` might implicitly rely on `account_index` and `dictionary_attached` to derive `source_rows`, but this is not explicitly stated in the tool's documentation.  
- **Pre-existing Data**: `source_rows` could have been part of `base_worksheet`, but the trajectory explicitly lists it as `initially_missing`, making this unlikely.  

---

### Skill Constraints:  
- **Applicability**: Valid only when `account_index` and `dictionary_attached` are already present.  
- **Limitation**: Cannot be generalized to all cases; further testing is required to confirm if `expand_account` reliably generates `source_rows` in other contexts.  

This skill is provisional and should be validated against additional trajectories where `source_rows` is required but not explicitly produced by other tools.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: Account Index Generation via Expansion and Indexing

**Supported Rules:**  
1. **Prerequisite Expansion:** If `account_expanded` is not present in `available_outputs`, expand the account group (`expand_account`) before performing `index_accounts`.  
2. **Sequential Processing:** After ensuring `account_expanded` is available, apply `index_accounts` to produce `account_index`.  
3. **Publication:** Once `account_index` is generated, use `publish` to submit the deliverable.  

**Applicability:**  
- Valid when the target output is `account_index` and `account_expanded` is missing (as in trajectory R09).  
- Requires `base_worksheet`, `period_expanded`, and `store_expanded` from `starting_stock`.  

**Unresolved Cases:**  
- If `account_expanded` is already present, `expand_account` is unnecessary.  
- The sequence may vary if other prerequisites (e.g., `dictionary_attached`) are missing, but these are not tested here.  

**Evidence:**  
- Trajectory R09 shows `expand_account` → `index_accounts` → `publish` succeeds when `account_expanded` is initially missing.  
- `index_accounts` directly produces `account_index` after expansion, confirming expansion as a prerequisite.  

**Alternative Explanations:**  
- If `account_expanded` were already available, `expand_account` could be skipped, but this case does not test that scenario.  
- The `publish` step’s success depends on `account_index` being the sole required output, which aligns with the task’s target.  

**Caveats:**  
- A single example (R09) does not confirm this rule applies universally.  
- Other tools (e.g., `load_dictionary`, `map_lines`) may interact with `account_index` in different workflows.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Mapping Requires Prerequisite Expansions and Dictionary Attachment

**Supported Rule**:  
To produce the required output `mapped_rows`, the operation `map_lines` must be executed **after** the following prerequisites:  
1. `expand_period` (to open the period group).  
2. `expand_account` (to open the account group).  
3. `load_dictionary` (to attach the account dictionary).  

**Applicability**:  
This rule applies when the target deliverable explicitly requires `mapped_rows` and the initial worksheet includes `store_expanded` and `account_index` as starting stock. The sequence ensures that all necessary groupings and mappings are available for `map_lines` to assign reporting lines.  

**Unresolved Cases**:  
- **Alternative Expansions**: If other groups (e.g., `expand_store`) are required, this trajectory does not account for them. The evidence here rules out the necessity of `expand_store` or `aggregate` for the specific deliverable.  
- **Missing Prerequisites**: If `account_index` or `dictionary_attached` is absent, `map_lines` would fail, but this case assumes they are already present.  

**Observations from Trajectory R10**:  
- The sequence `expand_period → load_dictionary → expand_account → map_lines → publish` successfully achieved the target.  
- The `mapped_rows` output was validated by the terminal `publication_accepted` status, confirming the rule’s validity in this context.  

**Caveats**:  
This rule is provisional and derived from a single successful trajectory. It does not generalize to all scenarios, as other workflows may require additional steps (e.g., `expand_store` or `aggregate`) depending on the deliverable’s requirements.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Expand Period Prerequisite Check  
**Supported Rule**: Attempting `expand_period` without ensuring the period group is exposed or necessary intermediate outputs (e.g., `mapped_rows`, `dictionary_attached`) are available may result in failure.  
**Applicability**: Valid when the worksheet lacks required dependencies for period expansion, as observed in trajectory **R11**.  
**Unresolved Case**: The failure in R11 could stem from missing prerequisites (e.g., unprocessed source rows or unexpanded groups) rather than the tool itself. Further testing is needed to confirm if `expand_period` requires specific outputs (e.g., `source_rows` or `store_expanded`) to succeed.  
**Evidence**: In R11, `expand_period` failed after `load_dictionary` (step 4), despite `dictionary_attached` being available. This rules out the tool’s direct use without additional context.  
**Alternative**: The period group might require prior expansion of accounts or stores, or mapping steps, to be valid.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Dependency  
**Rule:** Loading the account dictionary (`load_dictionary`) requires the `account_index` to be built first.  
**Applicability:** This dependency is inferred from the failure of `load_dictionary` in trajectory R12 when `account_index` was not yet produced. The operation resulted in a `candidate_void` with irreversible failure, suggesting a missing prerequisite.  
**Unresolved Cases:**  
- **Alternative Explanation:** The failure might stem from an unrelated issue (e.g., missing dictionary file), not necessarily the absence of `account_index`.  
- **Untested Possibility:** The `load_dictionary` tool could function without `account_index` in other configurations, but this instance rules out that possibility.  
**Observations:**  
- Trajectory R12's step 4 failed to attach the dictionary, confirming that `account_index` is a prerequisite.  
- The sequence `expand_account` → `load_dictionary` was invalid, whereas `expand_account` → `index_accounts` → `load_dictionary` would be required.  
**Caveat:** This rule applies to the specific conditions of this instance and does not generalize to all scenarios.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill:  
**Dictionary Attachment Precedes Account Expansion**  
- **Rule**: To expand an account group (`expand_account`), the account dictionary must be attached to the worksheet (`load_dictionary`) first.  
- **Applicability**: This rule applies when the target output includes `account_expanded` and the `dictionary_attached` output is not yet present.  
- **Evidence**: In trajectory R13, the `expand_account` step failed with a `candidate_void` status, indicating a missing prerequisite. The failure rules out the possibility of expanding the account without the dictionary attached.  
- **Unresolved Case**: The trajectory did not include `load_dictionary`, leaving ambiguity about whether other prerequisites (e.g., `period_expanded` or `store_expanded`) might also be required. However, the failure explicitly links the absence of the dictionary to the void status.  
- **Alternative Explanations**: The failure could also stem from missing outputs like `mapped_rows` or `source_rows`, but the `candidate_void` status directly ties the issue to the dictionary prerequisite.  

### Observations:  
- **Confirmed**: `expand_account` requires `dictionary_attached` as a prerequisite.  
- **Unconfirmed**: Whether additional expansions (e.g., `period_expanded`) are required for `account_expanded` remains unresolved.  
- **Terminal Outcome**: The episode failed due to a void candidate, confirming the necessity of the dictionary for account expansion.  

This skill prioritizes attaching the dictionary before attempting account expansion, avoiding premature voids in subsequent steps.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Avoid Reapplying Index Accounts When `account_index` is Already Available

**Supported Rules:**  
- If `account_index` is present in `starting_stock` or `available_outputs`, applying `index_accounts` will void the candidate and fail.  
- The tool `index_accounts` is single-use; reapplying it after `account_index` exists is invalid.  

**Applicability:**  
This rule applies when the `account_index` is already available (e.g., from `starting_stock` or prior operations). It is critical in workflows where `account_index` is a prerequisite for subsequent steps like `map_lines`.  

**Unresolved Cases:**  
- If `account_index` is missing, `index_accounts` must be called. However, this scenario is not tested in the provided trajectory.  
- The necessity of `expand_account`, `expand_period`, or `expand_store` prior to `index_accounts` is untested, though the trajectory shows `expand_store` was applied before the failed `index_accounts`.  

**Evidence:**  
- **Trajectory R14** demonstrates that applying `index_accounts` when `account_index` is already present (from `starting_stock`) results in a `candidate_void` and task failure.  
- The terminal outcome confirms the failure was irreversible, ruling out the possibility of salvaging the workflow after this step.  

**Alternative Explanations:**  
- The failure might also stem from missing prerequisites for `index_accounts` (e.g., unexpanded account groups), but the trajectory does not test this.  
- The order of operations (e.g., expanding `store` before `index_accounts`) may influence success, but this is not validated in the evidence.  

**Conclusion:**  
The skill is to **check for the presence of `account_index` before invoking `index_accounts`** to avoid voiding the candidate. This rule is validated by R14 but remains conditional on the presence of `account_index` in the worksheet.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill:  
**Rule**: Attempting `map_lines` without `source_rows` as a prerequisite voids the candidate.  
**Applicability**: Valid when `map_lines` is called before `source_rows` is available.  
**Unresolved Cases**: If `source_rows` were available, `map_lines` might succeed, but this scenario was not tested.  

### Observations:  
- **Trajectory R15** shows `map_lines` failed with `candidate_void` after step 4, despite `source_rows` not being in the initial `starting_stock` or available outputs.  
- The failure rules out the possibility of completing the workflow without `source_rows`, but does not confirm whether `source_rows` would resolve the issue (untested).  
- The terminal outcome confirms the task failed due to incomplete outputs (`new_required_outputs_total` = 4, only 1 completed).  

### Key Distinction:  
- **Ruled Out**: `map_lines` can be applied without `source_rows`.  
- **Untested**: Whether alternative tools (e.g., `aggregate` or `load_dictionary`) could bypass `source_rows` if available.  

This skill emphasizes prerequisite dependency but avoids generalizing to all cases.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill:  
**Load Dictionary Before Mapping**  
When the target output requires `mapped_rows`, the `load_dictionary` tool must be executed before `map_lines` to avoid a candidate void. This is inferred from the failure of `map_lines` in trajectory R16, which lacked the prerequisite `dictionary_attached`.  

### Observations:  
- **Established**: The `map_lines` step failed due to a missing prerequisite (`dictionary_attached`), not due to insufficient work units or calls.  
- **Rules Out**: The failure was not caused by incorrect tool ordering (e.g., `map_lines` was called after `expand_account` and `index_accounts`), but by an unmet dependency on `dictionary_attached`.  
- **Unresolved**: The dependency chain between `load_dictionary` and `map_lines` is confirmed here, but other untested dependencies (e.g., `map_lines` requiring `account_index`) remain possible.  

### Applicability:  
This rule applies to workflows requiring `mapped_rows` as an intermediate output, ensuring `load_dictionary` is called before `map_lines`.  

### Citation:  
Trajectory R16 (step 4) demonstrates that omitting `load_dictionary` leads to a `candidate_void` when `map_lines` is applied.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Tool Ordering Dependency for Aggregation

**Supported Rule**:  
The `aggregate` tool requires the presence of `mapped_rows` as a prerequisite. Attempting to use `aggregate` before `map_lines` is executed will void the candidate, as demonstrated in trajectory R17. This establishes that `map_lines` must precede `aggregate` to produce valid `store_totals`.

**Applicability**:  
This rule applies when the target deliverable requires aggregation (e.g., `store_totals`) and the workflow includes both `map_lines` and `aggregate`. It is critical in scenarios where `mapped_rows` is a dependency for downstream operations like aggregation.

**Unresolved Cases**:  
- **Alternative Order**: If `expand_store` or `index_accounts` are performed after `aggregate`, could they still validate the workflow? (Untested in this trajectory.)  
- **Parallel Processing**: Could `load_dictionary` and `map_lines` be reordered without affecting the outcome? (Not evaluated here.)  

**Observations**:  
- Trajectory R17 failed at step 4 when `aggregate` was applied prematurely, resulting in a candidate void.  
- The initial `starting_stock` included `account_index` but not `mapped_rows`, confirming that `map_lines` is mandatory for aggregation.  

**Evidence Rules Out**:  
Using `aggregate` before `map_lines` invalidates the workflow, as shown by the irreversible failure in R17.  

**Preserved Alternatives**:  
- If `dictionary_attached` is missing, `map_lines` might fail, but this case already includes `load_dictionary`.  
- Other tools like `expand_account` or `inspect` could be interleaved without violating the dependency.  

This skill emphasizes the necessity of sequential tool execution in data processing pipelines, ensuring prerequisites are met before dependent operations.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Account Expansion Requirement**

**Supported Rule**:  
If the target deliverable requires `account_expanded`, then the operation `expand_account` must be executed before publication. This is necessary to materialize the original source account codes on the worksheet records.  

**Applicability**:  
This rule applies when the required output is explicitly `account_expanded` (as in the trajectory R18), and the available outputs do not include it. The trajectory's failure to call `expand_account` directly caused the publication rejection, confirming the necessity of this step.  

**Unresolved Case**:  
The trajectory did not test whether alternative operations (e.g., `map_lines` or `aggregate`) could indirectly produce `account_expanded`. However, the tool descriptions explicitly state that only `expand_account` generates this output, ruling out such possibilities in this context.  

**Observations**:  
- Trajectory R18 failed publication because `account_expanded` was missing, despite having `store_expanded` and `period_expanded`.  
- The `expand_account` step was omitted, which is the sole tool producing `account_expanded`.  
- The `inspect` step confirmed the initial missing outputs, including `account_expanded`.  

**Alternative Explanation**:  
While the trajectory prioritized expanding `store` and `period` groups, the required output `account_expanded` could not be fulfilled without explicitly calling `expand_account`. This highlights the importance of verifying prerequisites for publication.  

**Citation**:  
Trajectory ID: R18. Observations confirm that omitting `expand_account` leads to a failed publication, as `account_expanded` is not generated by other tools.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Dictionary Attachment and Publication Timing**

**Supported Rules:**  
1. **Load Dictionary Before Publication:** The `load_dictionary` tool must be executed prior to `publish` to satisfy the required output `dictionary_attached`. Failing to do so results in a rejected publication (as seen in trajectory R19, where `publish` was called prematurely).  
2. **Inspect to Validate Availability:** Use `inspect` to confirm missing outputs (e.g., `dictionary_attached`) before attempting publication. Trajectory R19’s initial inspection revealed `dictionary_attached` was missing, but the step was skipped.  
3. **Order Dependency:** Tools like `expand_account` or `map_lines` may generate intermediate outputs (e.g., `source_rows`), but these do not replace the necessity of `load_dictionary` for the target deliverable.  

**Applicability:**  
- Applicable when the target output explicitly requires `dictionary_attached` (e.g., "Dictionary handoff" work orders).  
- Valid for workflows where `load_dictionary` is a prerequisite for publication.  

**Unresolved Cases:**  
- **Alternative Path:** Could `map_lines` or `aggregate` indirectly fulfill the dictionary requirement? No—trajectory R19’s failure confirms `load_dictionary` is mandatory.  
- **Reordering Flexibility:** Might `expand_account` or other expansions replace `load_dictionary`? Evidence rules this out; `dictionary_attached` is a distinct output.  

**Citation:**  
- Trajectory R19’s rejected publication (step 4) directly demonstrates the necessity of `load_dictionary` before `publish`.  
- Initial inspection (step 1) confirmed `dictionary_attached` was missing, highlighting the need for proactive step validation.  

**Limitation:**  
A single trajectory cannot confirm whether `load_dictionary` is always required or if exceptions exist (e.g., pre-attached dictionaries). Further testing is needed.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**Rule**: If `expand_account` is applied and `source_rows` becomes available in `available_outputs`, publication can be attempted immediately without requiring `map_lines` or `aggregate`.  
**Applicability**: Valid when the target deliverable is `source_rows` and the required grouping keys (period, store, source account, signed amount) are already accessible via expanded groups or pre-existing data.  
**Unresolved Cases**:  
- The trajectory (R20) failed to publish after `expand_account` (step 3), suggesting `source_rows` might not be sufficient or additional steps (e.g., `map_lines`) could be required.  
- The presence of `source_rows` in `available_outputs` after step 3 (observation) implies it was generated by `expand_account`, but the terminal failure indicates it may not meet the target criteria (e.g., incomplete data, incorrect format).  

### Observations:  
- **Ruled Out**: `map_lines` and `aggregate` were unnecessary for the deliverable, as `source_rows` was already available post-`expand_account`.  
- **Untested Possibility**: Publishing after `expand_account` (step 3) could have succeeded, but the trajectory proceeded with redundant steps, leading to a rejected publication.  
- **Alternative Explanation**: `source_rows` might require further processing (e.g., validation, filtering) not accounted for in the observed steps.  

This skill highlights that `expand_account` may directly enable the deliverable, but its sufficiency depends on unverified data alignment with the target requirements.
</trajectory_skill>