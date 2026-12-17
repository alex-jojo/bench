<trajectory_skill id="R01">


### Provisional Skill: Store Expansion Sufficiency  
**Rule:** If the required output is `store_expanded`, expanding the store group directly satisfies the deliverable, enabling publication without additional steps.  
**Applicability:** Valid when the target output is explicitly `store_expanded` and no other grouping (e.g., account, period) is required.  
**Unresolved Cases:**  
- **Untested Possibility:** If nested group expansions (e.g., store → period) are needed, this rule may not apply.  
- **Evidence Rules Out:** Trajectory R01 shows that `expand_store` alone produces `store_expanded`, making further expansions or mappings unnecessary for this specific target.  

**Observations:**  
- Trajectory R01 achieved success by expanding the store group (`expand_store`) and publishing immediately, bypassing steps like `map_lines` or `aggregate`.  
- The terminal outcome confirms `store_expanded` was sufficient for the deliverable, with no need for intermediate mappings or aggregations.  

**Alternative Explanations:**  
- Other workflows might require `expand_store` followed by additional operations (e.g., `aggregate` for totals), but this case demonstrates that `store_expanded` alone meets the requirement.  
- The absence of `source_rows` or `mapped_rows` in the final state suggests the base worksheet already contained necessary data, avoiding the need for mapping.  

This skill is context-specific to the "Store handoff" task and does not generalize to all scenarios requiring grouping expansions.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Account Expansion as Direct Path to Required Output**

**Supported Rules:**  
1. **Expand the account group directly** to produce `account_expanded` when the target deliverable explicitly requires it.  
   - *Applicability:* Valid when `account_expanded` is the sole required output, and no other grouping expansions (e.g., `store_expanded`) are mandated.  
   - *Evidence:* Trajectory `R02` achieved the target by expanding `account` (step 3) before publishing, bypassing other expansions.  

2. **Publish immediately after achieving the required output** if no further processing is needed.  
   - *Applicability:* Valid when the worksheet meets the deliverable criteria (e.g., `account_expanded` is present).  
   - *Evidence:* Trajectory `R02` published after step 3, with no additional steps required.  

**Unresolved Cases:**  
- **Dependency on `store_expanded`:** The trajectory expanded `store` first (step 2), but the required output (`account_expanded`) was achieved without it. This suggests an **untested possibility** that `store_expanded` may not be a prerequisite for `account_expanded`. However, the evidence does not confirm or refute this dependency, as the task succeeded without it.  

**Alternative Explanations:**  
- **Order of expansions:** Expanding `store` first may be optional, but the system accepts it as a valid path.  
- **Tool independence:** Tools like `expand_store` and `expand_account` may operate independently, with no explicit dependency between them.  

**Caveats:**  
- A single trajectory cannot establish "always" or "never" rules. For example, `store_expanded` might be required in other contexts (e.g., if the deliverable involves store-level aggregation).  
- The success of `R02` does not rule out scenarios where additional expansions (e.g., `period_expanded`) are necessary for other deliverables.  

**Citation:**  
- Trajectory `R02` (ID: R02) demonstrates that `account_expanded` can be achieved directly via `expand_account`, with publication succeeding after minimal steps.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Period Expansion Requirement**

**Supported Rule:**  
When the target deliverable requires `period_expanded`, the `expand_period` tool must be applied **before** publication. This is necessary to materialize the period key on records, as demonstrated in trajectory R03, where `expand_period` was executed prior to successful publication.  

**Observations:**  
- In trajectory R03, `expand_period` was performed in step 3, producing `period_expanded` (available in step 3's observation).  
- Publication (step 4) succeeded only after `period_expanded` was available, confirming its necessity for the deliverable.  
- The sequence of expanding `store` and `account` groups (steps 1–2) was not strictly required for the period expansion to succeed, but these steps were included in the tool order.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_period` be applied independently without prior expansions of `store` or `account`? The evidence does not confirm or deny this, as trajectory R03 included those steps but does not isolate `expand_period` as a standalone action.  
- **Ruled Out:** Applying `expand_period` after publication (or without `period_expanded` being available) would fail, as publication requires the target output to be present.  

**Applicability:**  
This rule applies to work orders requiring `period_expanded` as a deliverable. It does not generalize to other outputs (e.g., `store_expanded` or `account_expanded`).  

**Caveat:**  
A single example (R03) cannot establish an "always" rule. Other workflows might require additional steps, but this trajectory confirms `expand_period` is essential for the period key.  

---  
**Citation:** Trajectory R03 (synthetic, success via `expand_period` + `publish`).
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Dictionary Handoff Efficiency  
**Rule**: When the required output is `dictionary_attached` and the starting stock includes `base_worksheet` and `account_index`, load the dictionary (`load_dictionary`) and publish immediately.  
**Applicability**: Valid for work orders where the deliverable is solely the dictionary attachment, and no additional processing (e.g., expansion, mapping, aggregation) is required.  
**Unresolved Cases**:  
- **Untested Possibility**: If other outputs (e.g., `mapped_rows`, `store_totals`) are required, this sequence might fail.  
- **Evidence Rules Out**: Steps like `expand_account` or `map_lines` are unnecessary here, as the trajectory succeeds without them.  
**Observations**:  
- Trajectory `R04` confirms that `load_dictionary` alone achieves the required output, enabling publication in 2 calls (vs. the minimum 2 calls).  
- The `inspect` steps verify the presence of prerequisites (`base_worksheet`, `account_index`) before loading the dictionary.  
**Note**: This rule is specific to the "dictionary handoff" task and does not generalize to workflows requiring additional processing steps.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Mapping Requires Dictionary and Period Expansion**

**Supported Rules:**  
1. **Load the dictionary** (`load_dictionary`) first to attach the account dictionary, which is a prerequisite for mapping.  
2. **Expand the period group** (`expand_period`) if `source_rows` are missing, as this action retrieves the necessary source data for mapping.  
3. **Map lines** (`map_lines`) after ensuring the dictionary is loaded and `source_rows` are accessible via period expansion.  
4. **Publish** the worksheet once `mapped_rows` is generated, as it meets the deliverable requirement.  

**Applicability:**  
This sequence is valid when the required output is `mapped_rows`, and `source_rows` are not directly available in the starting stock. It assumes that period-grouped data is necessary to unlock `source_rows`, and that the dictionary must be attached before mapping.  

**Unresolved Cases:**  
- **Alternative expansions:** If `source_rows` were under a different group (e.g., account or store), expanding that group might be required instead of the period group. This trajectory does not test such scenarios.  
- **Missing prerequisites:** If `load_dictionary` or `expand_period` fails, the workflow would terminate, but this case does not explore such failures.  

**Observations from Trajectory R05:**  
- The steps `load_dictionary` → `expand_period` → `map_lines` → `publish` succeeded in producing `mapped_rows` with 4 calls, matching the optimal minimum.  
- The evidence rules out the need for expanding account/store groups in this instance, as they were already present in starting_stock.  

**Caveat:**  
This skill is provisional and applies specifically to cases where `source_rows` are period-grouped and require expansion. Other configurations may demand different steps.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Reporting-Line Mapping Dependency Chain**

**Supported Rules:**  
1. **Indexing First:** To produce `mapped_rows`, the `index_accounts` tool must be executed first to generate `account_index`, as evidenced by the trajectory's success.  
2. **Dictionary Attachment:** The `load_dictionary` tool must precede `map_lines` to ensure the account dictionary is attached, enabling accurate reporting line assignment.  
3. **Publishing Final State:** Once `mapped_rows` is generated, `publish` can be used to submit the worksheet, as confirmed by the accepted publication in the terminal outcome.  

**Applicability:**  
This sequence applies to work orders requiring `mapped_rows` as the deliverable, provided the starting_stock includes `source_rows` and the necessary expansions (`account_expanded`, etc.) are already available.  

**Unresolved Cases:**  
- **Alternative Tool Orders:** While `aggregate` or `expand_*` tools are listed in the initial tool order, they were not used in this trajectory. Their omission may not invalidate the skill but suggests potential variability in tool selection depending on additional requirements (e.g., store-level aggregation).  
- **Missing Prerequisites:** If `account_index` or `dictionary_attached` were absent, `map_lines` would fail, but this was not observed here.  

**Citations:**  
- Trajectory `R06` demonstrates the successful execution of `index_accounts` → `load_dictionary` → `map_lines` → `publish` without conflicts.  
- Terminal feedback confirms the correct submission (`task_success`: `true`, `correct_submission`: `true`).  

**Note:** This skill is context-specific to the "Reporting-line detail" target and does not generalize to all deliverables (e.g., `store_totals` requiring `aggregate`).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Store Totals Publication Workflow  
**Supported Rules**:  
1. **Dependency Chain**: `load_dictionary` → `map_lines` → `aggregate` → `publish` is required to produce `store_totals` for publication.  
   - Observations from trajectory **R07** confirm that `load_dictionary` (step 1) and `map_lines` (step 2) must precede `aggregate` (step 3), which generates `store_totals`. Skipping any step voids the workflow (as per tool semantics).  
2. **Publication Trigger**: `publish` is valid only when `store_totals` exists in `available_outputs` (confirmed in step 4 of R07).  

**Applicability**:  
- Applies to work orders requiring grouped totals (e.g., "Deliver one signed total per period, store and reporting line").  
- Assumes `starting_stock` includes `source_rows`, `account_expanded`, `period_expanded`, and `store_expanded`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `expand_account/period/store` precede `load_dictionary`? Trajectory R07 does not test this, but tool descriptions state expansions open "outermost remaining groups," suggesting they may be optional or reorderable.  
- **Prerequisite Overlap**: If `account_index` is missing, does `map_lines` fail? R07’s success implies `account_index` was already available in `starting_stock`.  

**Citations**:  
- Trajectory **R07** (ID: ledger-r04-training-07) demonstrates a successful 4-call workflow with `store_totals` as the final output.  
- Tool semantics explicitly prohibit reusing operations or applying missing prerequisites, aligning with the observed step sequence.  

**Note**: This skill is provisional and cannot generalize to cases where `starting_stock` lacks critical outputs (e.g., missing `account_index` or `source_rows`).
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Group Expansion Sequence for Source Rows Availability

**Supported Rule**:  
Expanding the outermost groups (`store`, `account`, `period`) in the order `store → account → period` enables the emergence of `source_rows`, which can then be published as the deliverable. This sequence was critical in trajectory R08, where the availability of `source_rows` was confirmed after these three expansions.

**Applicability**:  
This rule applies when the target deliverable requires `source_rows` and the initial worksheet includes `base_worksheet`, `account_index`, and `dictionary_attached`. The sequence ensures prerequisites for `source_rows` (e.g., expanded groups) are met before publication.

**Unresolved Cases**:  
- **Alternative Order**: The evidence does not rule out other expansion orders (e.g., `account → period → store`) as valid in different configurations.  
- **Missing Prerequisites**: If any group (e.g., `period`) is already expanded, the sequence may need adjustment.  
- **No Expansion Needed**: If `source_rows` are already present in `starting_stock`, expansions are unnecessary.  

**Citations**:  
- Trajectory R08: After expanding `store`, `account`, and `period`, `source_rows` became available (`available_outputs` included `source_rows` at step 3).  
- Publication succeeded on the 4th call, confirming the sequence’s efficacy.  

**Note**: This rule is provisional and context-specific. Further testing is required to generalize.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Account Index Creation via Period Expansion

**Supported Rules:**  
If `account_expanded` and `store_expanded` are available, expand the period group to obtain `source_rows`, then apply `index_accounts` to generate `account_index`. Publish the worksheet once `account_index` is produced.  

**Applicability:**  
This sequence is valid when the target deliverable is `account_index`, and `source_rows` are not directly available. The period expansion is necessary to unlock `source_rows` for indexing.  

**Unresolved Cases:**  
- If `source_rows` are already present without period expansion, this step may be redundant.  
- Alternative paths (e.g., expanding account/store first) might exist but are not tested here.  

**Evidence:**  
Trajectory `R09` confirms success by:  
1. Using `expand_period` to unlock `source_rows` (previously missing).  
2. Applying `index_accounts` to create `account_index` (required output).  
3. Publishing successfully after meeting the deliverable.  

**Excluded Possibilities:**  
- Expanding `account` or `store` again is unnecessary since they were already in `starting_stock`.  
- Directly using `index_accounts` without period expansion would fail due to missing `source_rows`.  

**Note:** This rule does not generalize to all scenarios but is valid for the recorded conditions where period expansion is required to access `source_rows`.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Mapping Workflow for Reporting Lines

**Supported Rules:**  
To produce `mapped_rows` for the target deliverable, the following sequence is valid:  
1. **Expand account** (`expand_account`) to unlock account-level data.  
2. **Load the dictionary** (`load_dictionary`) to attach the account dictionary for mapping.  
3. **Expand period** (`expand_period`) to access period-specific context.  
4. **Map lines** (`map_lines`) using the dictionary and expanded groups to assign reporting lines.  
5. **Publish** (`publish`) once `mapped_rows` is achieved.  

**Applicability:**  
This sequence works when:  
- The `account_index` (from `starting_stock`) is already available.  
- The task requires assigning reporting lines to source accounts, not aggregated totals.  
- No store expansion (`expand_store`) is needed for this specific deliverable.  

**Unresolved Cases:**  
- **Alternative order:** Could `expand_period` precede `expand_account`? The evidence does not rule this out, as the task succeeded with the current order.  
- **Missing prerequisites:** If `dictionary_attached` is absent, `map_lines` fails (as seen in the trajectory’s initial missing outputs).  
- **Store expansion:** The trajectory omitted `expand_store`, but the task succeeded. This does not confirm it is unnecessary in all cases.  

**Observations:**  
- The trajectory’s success validates the sequence but does not generalize to all scenarios.  
- `mapped_rows` is the sole required output, so aggregation (`aggregate`) or store expansion (`store_expanded`) is irrelevant here.  
- The `load_dictionary` step is critical, as its absence would prevent `map_lines` from operating.  

**Caveats:**  
- This rule applies to tasks requiring `mapped_rows` with existing `account_index` and no store-level aggregation.  
- A failed publication (e.g., missing `mapped_rows`) could result from skipped steps like `expand_period` or unattached dictionaries.  

**Trajectory Reference:**  
Trajectory `R10` demonstrates this workflow, achieving the target in 5 calls without voiding the candidate.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Prerequisite Validation for `expand_account`**

**Supported Rules:**  
1. **`expand_account` Requires Precondition Satisfaction**  
   - The `expand_account` tool cannot be applied unless its prerequisites (e.g., `source_rows`, `dictionary_attached`, or other unlisted dependencies) are already present on the worksheet.  
   - In this case, the failure of `expand_account` (step 4) rules out its applicability in the current state, as it triggered a `candidate_void` with irreversible consequences.  

2. **Prerequisite Order Matters**  
   - The sequence of operations (e.g., `index_accounts` → `load_dictionary` → `expand_account`) may not be sufficient to satisfy all dependencies. The failure suggests missing inputs (e.g., `source_rows` or unlisted artifacts) required for `expand_account`.  

**Unresolved Cases:**  
- **Alternative Prerequisites:** The exact prerequisites for `expand_account` are not explicitly defined in the tool description, leaving ambiguity about what was missing.  
- **Tool Interoperability:** It is untested whether other tools (e.g., `map_lines`, `aggregate`) could resolve the dependency gap or if reordering operations (e.g., `expand_store` before `expand_account`) might succeed.  

**Observations:**  
- **Trajectory R11** demonstrates that applying `expand_account` without meeting its prerequisites leads to immediate failure.  
- The `candidate_void` outcome confirms that the operation cannot proceed, but does not specify which prerequisite was missing.  

**Applicability:**  
This rule applies to instances where `expand_account` is required, but the worksheet lacks necessary inputs. It does not establish a universal "always" rule, as other trajectories may succeed with different prerequisites.  

**Citation:**  
Trajectory ID `R11` (step 4) shows `expand_account` failure due to unmet prerequisites, ruling out its use in this state.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Prerequisite  
**Supported Rule:** The `load_dictionary` tool must be executed **before** any expansion operations (`expand_account`, `expand_period`, `expand_store`) to avoid candidate voiding.  
**Applicability:** This rule applies when the required output `dictionary_attached` is a prerequisite for subsequent operations.  
**Observations:**  
- In trajectory R12, `load_dictionary` failed at step 4, voiding the candidate. This occurred after `expand_account` and `expand_period` were performed, indicating a missing prerequisite (the dictionary was not supplied in `starting_stock`).  
- The terminal outcome confirms the failure due to an irreversible void, ruling out the possibility of recovering the candidate.  
**Unresolved Case:** If the dictionary were supplied in `starting_stock`, the order of operations might not matter. However, the evidence here shows it was not available, making the sequence critical.  
**Alternative Explanation:** The failure could also stem from a missing dependency in the tool's execution (e.g., the dictionary file not being accessible), but the trajectory explicitly rules out this scenario by voiding the candidate.  
**Citation:** Trajectory R12 (step 4), terminal task success: `false`, `candidate_voided`: `true`.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: **Prerequisite for `expand_period`**

**Supported Rule:**  
The operation `expand_period` requires the prerequisite `dictionary_attached` to be present on the worksheet before it can be successfully applied. Attempting `expand_period` without this prerequisite results in a failure (as observed in trajectory R13).

**Applicability:**  
This rule applies when the target deliverable includes `period_expanded`, and the worksheet lacks `dictionary_attached` after prior steps. It is critical to ensure `load_dictionary` is executed before `expand_period` to avoid irreversible failures.

**Unresolved Cases:**  
- The failure in trajectory R13 could also stem from missing dependencies like `account_expanded` or `store_expanded`, but the evidence explicitly rules out `expand_period` being applied without `dictionary_attached`.  
- Alternative explanations (e.g., insufficient work units or incorrect order of expansions) are not confirmed here, as the failure was irreversible and tied to the absence of `dictionary_attached`.

**Citation:**  
Trajectory R13 demonstrates that `expand_period` failed when `dictionary_attached` was not available, confirming the necessity of `load_dictionary` as a prerequisite.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Avoid Redundant Operations on Preexisting Outputs

**Supported Rules:**  
- If an operation's output is already present in `starting_stock` or previously generated via prior steps, reapplying the operation voids the candidate.  
- **Applicability:** This rule applies when the tool's output (e.g., `account_index`) is already available in `available_outputs` before the operation is attempted.  

**Observations Establishing the Rule:**  
- In trajectory `R14`, `index_accounts` was attempted after `account_index` was already in `starting_stock`. This caused a `candidate_void` failure, confirming that redundant operations on preexisting outputs are prohibited.  
- The `inspect` step after `expand_store` confirmed `store_expanded` was available, but `index_accounts` failed due to an existing `account_index`, not because of missing prerequisites.  

**Untested Possibility vs. Rules Out:**  
- **Untested:** Perhaps `account_index` required additional prerequisites (e.g., `dictionary_attached`) to be valid. However, the trajectory does not confirm this, as `load_dictionary` was not executed.  
- **Rules Out:** The failure was explicitly caused by reapplying `index_accounts` to an already existing `account_index`, not by missing dependencies.  

**Preserved Alternative Explanations:**  
- If `account_index` in `starting_stock` was incomplete or invalid, the failure might stem from that. However, the trajectory provides no evidence to support this, so it remains an unresolved case.  

**Example Context:**  
In a scenario where `mapped_rows` is already present, attempting `map_lines` again would void the candidate, as the output is redundant. This aligns with the observed failure in `R14`.  

**Limitation:** A single failure does not confirm an "always" rule; it only validates the rule in this specific case.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Mapping Requires Source Rows  
**Supported Rule**: The `map_lines` tool requires the `source_rows` output to be available before it can be applied. Missing `source_rows` leads to an irreversible failure (candidate_void).  
**Applicability**: This rule applies when `map_lines` is used in a trajectory where `source_rows` is not present in `available_outputs`.  
**Unresolved Case**: The trajectory in question (R15) failed due to missing `source_rows`, but other prerequisites (e.g., `period_expanded`, `store_expanded`) might also be required for successful aggregation.  
**Observations**:  
- **Rules Out**: Using `map_lines` without `source_rows` (as in R15) results in failure.  
- **Preserves Alternative**: If `source_rows` is present, `map_lines` may succeed, but other dependencies (e.g., expanded groups) could still affect outcomes.  
**Citation**: Trajectory R15 (step 4) shows `map_lines` failing due to missing `source_rows` in `initially_missing_outputs`.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Prerequisite Dependency for Mapping**

**Supported Rule**:  
`map_lines` requires `dictionary_attached` as a prerequisite. Failure to attach the account dictionary before invoking `map_lines` results in a voided candidate and terminates the order.  

**Applicability**:  
This rule applies when `map_lines` is used to assign reporting lines, and the account dictionary is not already attached to the worksheet. The trajectory demonstrates that omitting `load_dictionary` leads to a critical failure in the mapping process.  

**Unresolved Cases**:  
- If the dictionary is already attached (e.g., from prior steps or supplier-supplied data), `map_lines` may succeed without `load_dictionary`.  
- Alternative workflows might bypass `load_dictionary` if the dictionary is implicitly available, though this is not confirmed in the provided context.  

**Observations**:  
- Trajectory **R16** failed at `map_lines` due to missing `dictionary_attached` (step 4).  
- `load_dictionary` was listed in the tool order but not executed, indicating a possible oversight in the sequence.  
- The failure confirms that `dictionary_attached` is a critical prerequisite for `map_lines`, as its absence invalidates the operation.  

**Caveat**:  
This rule is derived from a single instance and does not generalize to all scenarios. Other trajectories may exhibit different dependencies or success paths.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**Load the dictionary before mapping lines to generate `mapped_rows`.**  

#### Observations:  
1. **Necessary Dependency**: The `load_dictionary` tool must be executed first to attach the account dictionary, as it is a prerequisite for `map_lines` (which produces `mapped_rows`). The trajectory confirms this by showing `dictionary_attached` becomes available after `load_dictionary` (step 2).  
2. **Irrelevant Step**: The `aggregate` tool was applied prematurely (step 4), but it failed because `aggregate` requires `mapped_rows` or `store_totals` as inputs, which were not yet available. This action was unnecessary for the target output (`mapped_rows`) and caused the candidate to void.  
3. **Untested Possibility**: The trajectory does not test whether `aggregate` could be used in a different order or context (e.g., after `map_lines`). However, the evidence rules out its use here due to the failed void.  
4. **Alternative Explanations**: The failure might stem from missing prerequisites (e.g., unexpanded groups like `store_expanded`), but the `load_dictionary` step was correctly executed.  

#### Applicability:  
This skill applies when the target deliverable is `mapped_rows` and the `dictionary_attached` output is required. It does **not** apply to workflows requiring `store_totals` or other aggregations.  

#### Unresolved Cases:  
- Whether `aggregate` could be valid in a different sequence (e.g., after `map_lines`).  
- Whether missing expansions (e.g., `store_expanded`) could have influenced the failure.  

#### Cited Evidence:  
- Trajectory **R17** shows `load_dictionary` succeeds (step 2), while `aggregate` fails (step 4) due to voiding.  
- The terminal outcome confirms the task failed, with `aggregate` as the first error.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Period Expansion Precedes Publication**  
**Supported Rule**: If the target requires materializing a period key, the `expand_period` tool must be applied before `publish`.  
**Applicability**: This rule applies when the required output includes `period_expanded` (e.g., "Period handoff" work orders).  
**Observations**:  
- Trajectory R18 failed to produce `period_expanded`, leading to rejected publication.  
- Steps expanded `store` and `account` but omitted `period`, violating the dependency chain.  
- The terminal feedback confirms that `period_expanded` was not among the completed outputs.  

**Unresolved Case**:  
- The trajectory does not test whether `expand_period` is strictly required or if alternative steps (e.g., `map_lines` or `aggregate`) could suffice.  
- The evidence rules out completing the task without `period_expanded`, but does not confirm if other missing steps (e.g., `load_dictionary`) might also be critical.  

**Caveat**: A single trajectory cannot establish an "always" rule. This skill is provisional and requires validation on cases where `period_expanded` is explicitly required.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill:  
**"Load the account dictionary before publishing to satisfy the 'dictionary_attached' requirement. Failure to do so results in a rejected publication, as demonstrated in trajectory R19."**

### Observations:  
- **Trajectory R19** failed to include the `load_dictionary` tool, leaving `dictionary_attached` unproduced.  
- The `publish` step was attempted prematurely, leading to a **publication rejection** (terminal `task_success`: `false`).  
- The `inspect` steps confirmed the absence of `dictionary_attached` and other required outputs (e.g., `mapped_rows`, `store_totals`) at critical points.  

### Distinguished Cases:  
- **Untested possibility**: Loading the dictionary might not always be required (e.g., if the dictionary is pre-attached).  
- **Evidence rules out**: The failure in R19 explicitly shows that omitting `load_dictionary` invalidates the deliverable, confirming its necessity in this context.  

### Applicability:  
This rule applies when the target output explicitly requires `dictionary_attached` (e.g., "dictionary handoff" work orders). It does not generalize to cases where the dictionary is already attached or where other outputs suffice.  

### Unresolved Cases:  
- If the dictionary is pre-attached (e.g., via `starting_stock`), `load_dictionary` might be redundant.  
- The order of operations (e.g., expanding groups before loading the dictionary) may vary without affecting the outcome.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**"If `source_rows` is available, publish the worksheet to meet the deliverable. However, additional steps like `map_lines` or `aggregate` may be required if the publication is rejected, depending on the required output's dependencies."**

---

### Observations:  
1. **`source_rows` was available after Step 3** (expanding the period group). This aligns with the target deliverable of "one original posting per row with period, store, source account, and signed amount."  
2. **Publication was rejected** in Step 6 despite `source_rows` being present, suggesting that the system may require additional processing (e.g., `map_lines` or `aggregate`) to validate the output.  
3. **Untested possibility**: The rejection might stem from missing intermediate outputs like `mapped_rows` or `store_totals`, even though the target explicitly names `source_rows`.  
4. **Evidence rules out**: The trajectory's failure does not invalidate the possibility that `source_rows` alone could suffice, as the rejection could be due to external constraints (e.g., missing metadata or formatting).  

---

### Applicability & Unresolved Cases:  
- **Applicable**: When `source_rows` is generated directly (e.g., via `expand_period`), publication may be valid.  
- **Unresolved**: Whether `map_lines` or `aggregate` are mandatory for publication, even if `source_rows` meets the deliverable. A single example (this trajectory) cannot confirm an "always" or "never" rule.  

---

### Citation:  
Trajectory **R20** shows `source_rows` becomes available after Step 3 but is not sufficient for publication, highlighting the need to preserve alternative explanations (e.g., missing prerequisites or external validation rules).
</trajectory_skill>