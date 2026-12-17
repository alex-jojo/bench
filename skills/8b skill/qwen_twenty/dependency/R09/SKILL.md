<trajectory_skill id="R01">


### Skill: Direct Store Expansion for Required Output  
**Supported Rule**: If the required output is `store_expanded`, expanding the store group directly produces the necessary materialized store key, enabling publication without additional processing steps.  
**Applicability**: Valid when the target deliverable explicitly requires `store_expanded` and no other grouping or mapping operations are needed.  
**Unresolved Cases**: This trajectory does not account for scenarios requiring aggregation (`store_totals`) or mapping (`mapped_rows`). Other workflows might necessitate intermediate steps like `load_dictionary` or `index_accounts`, but this example rules out such dependencies for the specific target `store_expanded`.  
**Citation**: Trajectory R01 demonstrates that expanding the store (`expand_store`) alone achieves the required output, allowing publication with minimal calls. The evidence excludes the need for additional tools in this case.  

**Note**: This rule is provisional and applies only to the observed conditions. Alternative workflows with different deliverables may require additional steps.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Period Expansion for Target Output

**Supported Rule**:  
If the required output is `period_expanded`, apply the `expand_period` tool directly. This action materializes the period key on the worksheet's records, fulfilling the target deliverable.  

**Applicability**:  
This rule applies when the work order explicitly requires `period_expanded` as the final output and the starting_stock includes the base worksheet and `account_index` (as in the example). It assumes no additional grouping (e.g., store or account) is needed beyond period expansion.  

**Unresolved Cases**:  
- **Alternative Groupings**: Expanding other groups (e.g., `store_expanded`) may be unnecessary here but could be required in other workflows with different deliverables. The evidence does not rule out their use in unrelated tasks.  
- **Order of Operations**: The trajectory included an unused `expand_store` step, but the publication succeeded after `expand_period`. This suggests that intermediate expansions are not mandatory for achieving `period_expanded`, though they might be needed for other outputs.  

**Evidence**:  
- Trajectory **R02** shows that `expand_period` (step 3) directly produced `period_expanded`, enabling successful publication (step 4).  
- The `period_expanded` output was not available initially, confirming that `expand_period` was the missing step.  

**Excluded Possibility**:  
The evidence rules out the necessity of `expand_store` for achieving `period_expanded` in this case. However, it does not invalidate the use of such steps in scenarios requiring multiple groupings.  

**Note**: This rule is provisional and applies only to the specific conditions observed in the trajectory. Generalization requires further validation.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill:  
**When the required output is `account_expanded`, perform `expand_account` to generate it.**  

### Observations:  
- The trajectory demonstrates that `expand_account` directly produces `account_expanded` (step 3), which matches the work order's required output.  
- The `account_expanded` output becomes available after `expand_account` is applied, enabling successful publication (step 4).  
- No other tool in the trajectory generates `account_expanded`, ruling out alternative pathways for this specific output.  

### Untested Possibilities vs. Ruled Out Cases:  
- **Untested possibility**: Could `load_dictionary` or `map_lines` indirectly enable `account_expanded`?  
  - **Ruled out**: The trajectory does not use these tools, and their descriptions do not link them to generating `account_expanded`.  
- **Alternative explanation**: Might `expand_store` or `expand_period` suffice for the task?  
  - **Ruled out**: The required output explicitly specifies `account_expanded`, which only `expand_account` produces.  

### Applicability:  
This skill applies when the deliverable explicitly requires `account_expanded` and no other tool in the workflow can generate it. It does not generalize to cases where other outputs (e.g., `store_totals`) are needed.  

### Citation:  
Trajectory **R03** confirms that `expand_account` is the sole pathway to `account_expanded` in this instance.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: Dictionary Attachment and Publication  
**Supported Rule**: If the `dictionary_attached` output is achieved via `load_dictionary`, publication can proceed immediately if the required output is the sole deliverable.  
**Applicability**: Valid when the work order’s target explicitly requires only `dictionary_attached` and no further processing (e.g., mapping, aggregation) is needed.  
**Unresolved Cases**:  
- **Untested**: If additional outputs (e.g., `mapped_rows`, `store_totals`) were required, steps like `map_lines` or `aggregate` might be necessary before publication.  
- **Ruled Out**: Expansions (`expand_account`, `expand_period`, etc.) are unnecessary here, as the trajectory succeeded without them.  

**Observations**:  
- Trajectory **R04** confirms that `load_dictionary` (step 2) produces `dictionary_attached`, enabling direct publication (step 4) without intermediate expansions or mappings.  
- The terminal outcome (`task_success`: true) validates that meeting the required output alone satisfies the deliverable.  

**Limitation**: This rule applies only to cases where the target output is singular and does not depend on downstream processing. Multiple outputs or dependencies would require additional steps.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Reporting-Line Assignment via Mapped Rows**

**Supported Rules:**  
1. **Prerequisite Order:** To produce `mapped_rows`, the sequence `load_dictionary → expand_account → map_lines` must be executed before `publish`.  
   - *Applicability:* Valid for work orders requiring `mapped_rows` as the deliverable, where `starting_stock` includes `account_index` and `period_expanded/store_expanded`.  
   - *Observation:* Trajectory R05 successfully achieves `mapped_rows` only after `load_dictionary` (step 1), `expand_account` (step 2), and `map_lines` (step 3).  

2. **Single-Use Constraints:** Once `map_lines` is applied, reusing it or other tools (e.g., `aggregate`) voids the candidate (as seen in the irreversible failure rule).  
   - *Applicability:* Critical for avoiding redundant steps in resource-constrained scenarios (e.g., limited `work_units`).  

**Unresolved Cases:**  
- **Alternative Paths:** Could `expand_period` or `expand_store` replace `expand_account` in some contexts? The evidence rules this out for this instance, as `expand_account` was explicitly required (step 2).  
- **Dictionary Dependency:** If `dictionary_attached` is already present (e.g., from prior steps), `load_dictionary` might be skipped. However, this trajectory assumes it is initially missing.  

**Caveats:**  
- This skill applies to the specific case where `mapped_rows` is the target and `account_index` is part of `starting_stock`.  
- A failed publication (e.g., missing `mapped_rows`) could result from omitting `expand_account` or `map_lines`, as seen in the irreversible failure rule.  

**Cited Evidence:**  
- Trajectory R05 (ID: R05) demonstrates the successful sequence of steps leading to `mapped_rows` and publication.  
- Observations confirm that `load_dictionary` and `expand_account` are prerequisites for `map_lines` in this context.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Mapping Line Assignment with Index and Dictionary  
**Supported Rule**: To produce `mapped_rows` for reporting-line detail, first execute `index_accounts` and `load_dictionary` to establish the account index and dictionary attachment. Then apply `map_lines` to assign reporting lines, followed by `publish` to submit the deliverable.  

**Applicability**: This sequence is valid when the target output is `mapped_rows`, and the starting_stock includes `source_rows` but lacks `account_index` and `dictionary_attached`. The trajectory confirms that these steps are necessary for the required output under the given conditions.  

**Unresolved Cases**:  
- **Alternative Paths**: If `dictionary_attached` or `account_index` were already present in starting_stock, `load_dictionary` or `index_accounts` might be skipped. However, this trajectory rules out such shortcuts for the recorded conditions.  
- **Untested Possibility**: Could `expand_*` tools (e.g., `expand_store`) be optional here? The trajectory does not test this, as the required output was achieved without them.  

**Observations**:  
- **Confirmed**: `index_accounts` (step 1) and `load_dictionary` (step 2) are prerequisites for `map_lines` (step 3), which generates `mapped_rows`.  
- **Terminal Success**: Publication (step 4) was accepted, validating the sequence.  
- **Evidence Rules Out**: Skipping `index_accounts` or `load_dictionary` would void the candidate, as seen in the irreversible failure semantics.  

**Citation**: Trajectory R06 (ID: R06) demonstrates this rule with a success score of 1.0 and optimal call efficiency.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Sequential Processing for Store Totals

**Supported Rule**:  
When the target deliverable requires `store_totals`, the sequence **`load_dictionary → map_lines → aggregate → publish`** is necessary. This order ensures prerequisites are met:  
1. `load_dictionary` attaches the account dictionary (required for `map_lines`).  
2. `map_lines` generates `mapped_rows` (prerequisite for `aggregate`).  
3. `aggregate` produces `store_totals` (the required output).  
4. `publish` submits the completed worksheet.  

**Applicability**:  
This sequence applies when the starting stock lacks `dictionary_attached`, `mapped_rows`, and `store_totals`, and the deliverable explicitly requires `store_totals`.  

**Unresolved Cases**:  
- If `mapped_rows` or `dictionary_attached` already exist in the starting stock, this sequence may be shortened.  
- Alternative tools (e.g., `expand_*` operations) might be required if grouping keys (period, store) are not pre-expanded.  

**Evidence**:  
Trajectory R07 (success) validates this sequence. Deviating from it (e.g., skipping `load_dictionary`) would violate prerequisites, as seen in the terminal feedback (`necessary_output_process_score`: 1.0 for correct steps).  

**Caveat**:  
This rule is context-specific to the deliverable `store_totals` and the starting stock in this instance. It cannot be generalized as an "always" rule.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill:  
**Sequence of Group Expansions for Source Rows Generation**  
*Rule:* When the target deliverable requires `source_rows` (original postings with period, store, account, and amount), expand the **store**, then **period**, then **account** groups in sequence. This sequence ensures the availability of `source_rows` for publication.  

**Applicability:**  
- Valid in cases where `starting_stock` includes `base_worksheet`, `account_index`, and `dictionary_attached`.  
- Requires that `expand_store`, `expand_period`, and `expand_account` are applied in that order to unlock `source_rows`.  

**Observations from Trajectory R08:**  
1. **Expansion Order Matters:** Expanding `store` (Step 1) → `period` (Step 2) → `account` (Step 3) sequentially added `source_rows` to `available_outputs`, enabling publication.  
2. **No Mapping Needed:** `map_lines` was not used, suggesting `source_rows` were directly accessible via account expansion (possibly via pre-existing `account_index` and `dictionary_attached`).  
3. **Publication Success:** Publishing after the three expansions met the deliverable requirements, validated by `task_success: true` and `publication_accepted`.  

**Unresolved Cases:**  
- **Alternative Tool Use:** Could `map_lines` or `aggregate` have been used instead of expansions? The evidence rules out this possibility here, as `source_rows` were available post-expansion without needing `mapped_rows` or `store_totals`.  
- **Order Variability:** While this sequence worked, other orders (e.g., expanding `account` first) might fail if prerequisites (e.g., `period_expanded`) are missing.  

**Caveats:**  
- This sequence is **not universally applicable** (e.g., if `source_rows` require explicit mapping via `map_lines`).  
- A single success does not guarantee optimality in all contexts (e.g., resource constraints or different starting stocks).  

**Cited Evidence:**  
- Trajectory R08: `expand_store` → `expand_period` → `expand_account` → `publish` achieved `task_success` with minimal calls (4).  
- `source_rows` became available only after `account_expanded` (Step 3).
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: Account Index Creation via Expansion and Indexing  
**Supported Rule**: To produce the `account_index`, first expand the `account` group using `expand_account`, then apply `index_accounts` on the base worksheet. This sequence ensures the prerequisite data structure (`account_expanded`) is available for indexing.  
**Applicability**: Valid when the target deliverable is `account_index`, and the base worksheet contains the supplier's batch. Requires `expand_account` to be performed before `index_accounts`.  
**Unresolved Cases**:  
- **Untested Possibility**: Could `index_accounts` operate without `account_expanded` in alternative configurations?  
- **Evidence-Ruled Out**: Other expansions (e.g., `period_expanded`, `store_expanded`) are not required here, as the trajectory succeeds without them.  
**Observations**:  
- Trajectory `R09` confirms `expand_account` → `index_accounts` → `publish` achieves the goal in 4 calls.  
- The `account_index` is directly produced by `index_accounts` after expansion, with no need for intermediate aggregation or mapping steps.  
**Note**: This rule is specific to the "Account index handoff" task; other workflows may vary.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**"To produce `mapped_rows`, expand `account_expanded` and `period_expanded` groups, load the dictionary, and apply `map_lines` after ensuring `source_rows` are accessible."**  

### Observations:  
- **Necessary Steps**: The trajectory demonstrates that `expand_period` (step 1) and `expand_account` (step 3) are required to unlock `source_rows` (step 3 observation). Without these expansions, `source_rows` would not be available for `map_lines` (step 4).  
- **Dependency Chain**: `load_dictionary` (step 2) is critical to link accounts to supplier records, enabling accurate mapping.  
- **Publication Trigger**: `mapped_rows` (produced in step 4) meets the deliverable requirement, allowing `publish` (step 5) to succeed.  

### Distinguished Possibilities:  
- **Unsupported Alternative**: Skipping `expand_period` or `expand_account` would prevent access to `source_rows`, invalidating the mapping step.  
- **Untested Case**: If `source_rows` were already available externally, this sequence might be shortened, but the evidence here rules out such a scenario.  

### Applicability:  
This sequence applies when `source_rows` are not pre-supplied and require group expansions to unlock. It does **not** establish a universal rule, as other workflows might involve different dependencies.  

### Citation:  
Trajectory **R10** confirms this path as optimal (5 calls, 100% efficiency). Alternative steps (e.g., reordering expansions) would fail due to missing prerequisites.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Period Expansion Prerequisites**

**Supported Rule:**  
Expanding a period group (`expand_period`) requires the worksheet to have the period group exposed as the outermost remaining group. This must be done after loading the account dictionary (`load_dictionary`) and indexing accounts (`index_accounts`), as these steps establish necessary contextual data for group expansion.

**Applicability:**  
This rule applies to work orders requiring `period_expanded` as a deliverable, where the base worksheet contains a supplier batch and starting_stock includes `base_worksheet`. It assumes the period group is not already expanded or voided by prior operations.

**Observations from Trajectory R11:**  
- **Step 4** failed with `candidate_void` when `expand_period` was attempted, indicating a prerequisite was unmet.  
- The failure rules out the possibility of applying `expand_period` in this context without first ensuring the period group is the outermost exposed group and that prior steps (e.g., `load_dictionary`, `index_accounts`) are completed.  
- The example does not confirm whether the period group was exposed or if other dependencies (e.g., unmentioned group states) were missing.

**Unresolved Cases:**  
- The exact prerequisite for `expand_period` is untested. It could depend on group exposure order, data readiness, or unobserved state checks.  
- Alternative explanations for the failure include:  
  - The period group was not exposed (e.g., another group like `store` or `account` was expanded first).  
  - The base worksheet lacked required metadata for period expansion.  
  - A missing intermediate step (e.g., `map_lines` or `load_dictionary`) indirectly invalidated the operation.  

**Caveat:**  
A single failure (e.g., R11) cannot establish an "always" or "never" rule. The skill highlights a dependency pattern but does not confirm all conditions.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Dependency  
**Supported Rule**: Loading the account dictionary (`load_dictionary`) is a required step to achieve the target output (`dictionary_attached`), but its success depends on unresolved prerequisites.  
**Applicability**: This rule applies when the target output explicitly requires `dictionary_attached`, and the worksheet lacks this output after attempting `load_dictionary`.  
**Unresolved Cases**:  
- The failure of `load_dictionary` in this trajectory (step 4) could stem from missing inputs (e.g., the dictionary file not being supplied) or an incorrect order of operations (e.g., expanding groups before loading the dictionary).  
- The evidence does not confirm whether the dictionary was available or if the operation was irreversibly blocked by prior steps (e.g., `expand_account`/`expand_period`).  
**Alternative Explanations**:  
1. The dictionary might have been missing from the starting_stock, making `load_dictionary` impossible.  
2. The operation could have failed due to a dependency on an unexpanded group (e.g., `store_expanded` not being active).  
3. The failure might be a false positive, as the tool’s description does not explicitly list prerequisites for `load_dictionary`.  

**Observations**:  
- The trajectory confirms that `load_dictionary` was attempted but resulted in a `candidate_void` (step 4), ruling out its success in this case.  
- No prior steps (e.g., `index_accounts`, `map_lines`) were performed, suggesting the failure occurred before reaching the publication step.  

**Citation**: Trajectory `R12` (step 4) shows `load_dictionary` failing irreversibly, while `inspect` (step 1) confirms the initial absence of `dictionary_attached`.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: **Dictionary Attachment as a Prerequisite for Account Expansion**

**Supported Rules:**  
- **Rule 1:** Expanding an account group (`expand_account`) requires the account dictionary to be attached (`dictionary_attached`) before execution.  
- **Rule 2:** The `expand_account` operation cannot be performed if the dictionary is missing, leading to an irreversible failure (candidate void).  

**Applicability:**  
This rule applies when the target deliverable involves expanding account groups (e.g., `account_expanded`). It is critical in scenarios where the worksheet lacks the `dictionary_attached` output, as observed in trajectory **R13**.  

**Unresolved Cases:**  
- **Alternative Explanation:** The failure in R13 might not solely depend on the missing dictionary. Other prerequisites (e.g., `account_index` or `base_worksheet`) could also influence the outcome, but the evidence does not confirm this.  
- **Untested Possibility:** The dictionary might not always be required for `expand_account`, depending on the data structure or configuration. This remains unverified.  

**Observations:**  
- **Trajectory R13** demonstrates that attempting `expand_account` without `dictionary_attached` results in a void, confirming the necessity of the dictionary in this case.  
- **Evidence Rules Out:** The possibility of successfully expanding accounts without the dictionary in this specific context.  

**Note:** This skill is provisional and applies to the recorded conditions. It does not establish an absolute rule but highlights a critical dependency in the observed scenario.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Avoid Reapplying Single-Use Processing Steps

**Supported Rules:**  
If `account_index` is already present in `starting_stock` or `available_outputs`, skip calling `index_accounts` to prevent voiding the candidate. This applies when the target deliverable requires `source_rows` and the starting stock includes `account_index`.  

**Applicability:**  
This rule is valid in cases where the supplier or prior steps have already fulfilled the prerequisite for `index_accounts`. For example, if `account_index` is listed in `starting_stock`, reapplying `index_accounts` will trigger a irreversible failure, as observed in trajectory R14.  

**Unresolved Cases:**  
- If `account_index` is absent from `starting_stock` and `available_outputs`, `index_accounts` may be necessary. However, this scenario is not tested in the provided evidence.  
- The order of operations (e.g., expanding groups like `store_expanded` before mapping) may affect success, but this dependency is not explicitly validated here.  

**Citations:**  
- Trajectory R14: Attempting `index_accounts` after `account_index` was already in `starting_stock` caused a `candidate_void` error, confirming that reapplying single-use steps is invalid.  
- Public task context: Processing is single-use, and applying an operation already performed voids the candidate.  

**Alternative Explanations:**  
- The failure in R14 might also stem from missing prerequisites for `map_lines` or other steps, but the explicit void from `index_accounts` is the terminal cause.  
- If `account_index` were not in `starting_stock`, `index_accounts` would be required, but this case is not tested.  

**Conclusion:**  
This skill prioritizes checking for existing outputs before applying processing steps, avoiding conflicts and ensuring efficient use of calls.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Mapping Requires Source Rows

**Supported Rule**:  
`map_lines` must be preceded by `source_rows` in the worksheet. The absence of `source_rows` in the initial `starting_stock` or derived outputs (e.g., `base_worksheet`) invalidates its application, as demonstrated in trajectory R15.  

**Applicability**:  
This rule applies when the target deliverable (e.g., `store_totals`) depends on `mapped_rows`, which in turn requires `source_rows`. The failure in R15 confirms that `map_lines` cannot proceed without `source_rows`.  

**Unresolved Cases**:  
- **Source Rows Generation**: The trajectory does not include steps to generate `source_rows` from `base_worksheet` or other outputs. This could involve untested tools (e.g., `expand_account`, `expand_period`, or `expand_store`) or unlisted operations.  
- **Alternative Dependencies**: The failure might stem from missing prerequisites (e.g., `account_expanded` or `dictionary_attached`) rather than `source_rows`, but the terminal outcome rules out this possibility.  

**Observations**:  
- Trajectory R15 failed at `map_lines` due to missing `source_rows` (not listed in `available_outputs` after `load_dictionary`).  
- The `starting_stock` includes `base_worksheet`, but `source_rows` is not explicitly derived from it in this case.  

**Caveat**:  
A single failure does not confirm `source_rows` is always required. Other untested factors (e.g., incomplete expansions) could also cause `map_lines` to fail. However, the evidence definitively rules out using `map_lines` without `source_rows`.  

**Citation**:  
Trajectory ID: `R15` (failed at step 4 due to missing `source_rows`).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill:  
**Mapping requires dictionary attachment**  
- **Applicability**: If `map_lines` fails with a candidate void, the missing prerequisite is likely `dictionary_attached`, which must be generated via `load_dictionary` before mapping.  
- **Observations**:  
  - In trajectory R16, `map_lines` failed at step 4, ending the order. The `source_rows` were available, but `dictionary_attached` was not in the initial `starting_stock` or added during processing.  
  - The `load_dictionary` tool was not used, suggesting a missing prerequisite for `map_lines`.  
- **Untested Possibility**: Loading the dictionary might resolve the failure, but this was not tested in the trajectory.  
- **Ruled Out**: The failure of `map_lines` does not definitively prove that `dictionary_attached` is always required (e.g., other missing steps like `expand_period` or `store_expanded` could also cause failure). However, the absence of `dictionary_attached` in the sequence aligns with the failure.  
- **Alternative**: The failure could stem from incomplete expansions (e.g., `period_expanded` or `store_expanded` not properly integrated) or untested dependencies between tools.  

**Note**: This skill applies to cases where `map_lines` fails without explicit evidence of other missing prerequisites.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**When the target output is `mapped_rows`, loading the dictionary (`load_dictionary`) is a prerequisite, and `map_lines` must be applied before `aggregate`.**  

### Observations:  
1. **`load_dictionary` was successfully executed** (step 2), adding `dictionary_attached` to available outputs.  
2. **`aggregate` was attempted** (step 4) but failed, voiding the candidate. This rules out `aggregate` as a valid step for achieving `mapped_rows` in this context.  
3. **`map_lines` was not executed** in the trajectory, but its prerequisite (`dictionary_attached`) was met. This suggests an untested possibility: `map_lines` could have been used to produce `mapped_rows` instead of `aggregate`.  

### Distinguished Cases:  
- **Ruled Out**: Using `aggregate` directly after `load_dictionary` for `mapped_rows` (trajectory ID R17 failed here).  
- **Untested Possibility**: Applying `map_lines` after `load_dictionary` to generate `mapped_rows`, which might be the correct path but was not attempted in this case.  

### Applicability and Limitations:  
- **Applicable**: When `mapped_rows` is the required output and `dictionary_attached` is available.  
- **Unresolved**: Whether `map_lines` requires additional prerequisites (e.g., expanded groups like `store_expanded`) not explicitly stated in the trajectory.  
- **Alternative**: If `aggregate` is required, it must be preceded by `map_lines` to produce `mapped_rows` as input.  

This skill emphasizes the dependency chain for `mapped_rows` and highlights the failure of `aggregate` in this instance.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Necessity of `expand_account` for `account_expanded` Output**

**Supported Rule**:  
The `account_expanded` output is only achievable by explicitly invoking the `expand_account` tool. This is inferred from the trajectory's failure to meet the required output despite completing unrelated expansions (`store_expanded`, `period_expanded`).

**Applicability**:  
This rule applies to work orders requiring the `account_expanded` output as a deliverable. It is critical to include `expand_account` in the tool sequence when the target output depends on materializing source account codes.

**Observations**:  
- **Trajectory R18** failed to produce `account_expanded` because `expand_account` was omitted from the steps.  
- The `publish` step was rejected due to missing required outputs (`account_expanded`), confirming that `expand_account` is a prerequisite.  
- The `account_expanded` output is not derivable from other tools like `expand_store` or `expand_period`.  

**Untested Possibility**:  
It remains untested whether `expand_account` could be implicitly triggered by other operations (e.g., `map_lines` or `aggregate`). However, the tool descriptions explicitly state that `expand_account` produces `account_expanded`, ruling out indirect derivation.  

**Alternative Explanations**:  
- The `account_expanded` output might depend on additional prerequisites (e.g., `dictionary_attached` or `account_index`), which were already present in the starting stock.  
- The failure in R18 could also stem from resource constraints (e.g., insufficient work units), but the trajectory's `work_units` decreased appropriately after each step, indicating the issue is tool-specific.  

**Reservations**:  
This single example does not establish a universal rule. Other workflows might involve different dependencies, and the `account_expanded` output could theoretically be achieved through alternative means not explored here.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Dictionary Attachment as a Precondition for Publication**

**Supported Rule:**  
The `load_dictionary` tool must be executed **before** `publish` to produce the required output `dictionary_attached`, which is mandatory for a successful submission. This is inferred from the trajectory where publication failed due to the absence of `dictionary_attached`.

**Applicability:**  
This rule applies when the target deliverable explicitly requires `dictionary_attached` (e.g., "Dictionary handoff" work orders). It ensures the account dictionary is attached to the worksheet prior to finalizing the output.

**Unresolved Cases:**  
- **Alternative Path:** If `load_dictionary` is not required for other deliverables (e.g., non-dictionary handoff tasks), this step may be unnecessary.  
- **Order Dependency:** The trajectory omitted `load_dictionary`, but other steps (e.g., `expand_account`, `inspect`) might still be valid in different workflows.  

**Evidence:**  
Trajectory R19 failed publication due to missing `dictionary_attached` (terminal `correct_submission`: false). The `load_dictionary` tool was absent from the tool order, directly correlating to the rejection.  

**Caveat:**  
This rule is **not universal**—it applies only to work orders with `dictionary_attached` as a required output. A single example cannot confirm it as an absolute requirement across all scenarios.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **"Load Dictionary, Expand Period/Account, Map Lines, and Aggregate for Deliverable"**

#### **Supported Rules**  
1. **Dictionary Attachment**: `load_dictionary` is required to attach the account dictionary, ensuring mapping accuracy.  
   - *Applicability*: Always needed to link source accounts to supplier records.  
   - *Evidence*: Trajectory R20 starts with `load_dictionary`, and its completion is prerequisite for subsequent steps.  

2. **Group Expansion**: Expand `period` and `account` groups to unlock hierarchical data.  
   - *Applicability*: Required to access nested data (e.g., period, store, source account).  
   - *Evidence*: Trajectory R20 uses `expand_period` and `expand_account` to enable mapping.  

3. **Mapping Lines**: `map_lines` assigns reporting lines to original postings, fulfilling the target of "one original posting per row with period, store, source account, and signed amount."  
   - *Applicability*: Necessary to structure raw data into the required format.  
   - *Evidence*: Trajectory R20 invokes `map_lines` after expansion, producing `mapped_rows`.  

4. **Aggregation**: `aggregate` generates totals for grouping keys (e.g., store totals).  
   - *Applicability*: Required if the deliverable includes summarized data.  
   - *Evidence*: Trajectory R20 uses `aggregate` to produce `store_totals`, though publication failed.  

5. **Publication**: `publish` submits the worksheet, but success depends on meeting the exact deliverable.  
   - *Applicability*: Only valid if all required outputs (e.g., `source_rows`, `mapped_rows`) are present.  
   - *Evidence*: Trajectory R20 failed publication, indicating missing or incorrect outputs.  

---

#### **Untested Possibilities**  
- **Alternative Output**: The deliverable might require `mapped_rows` instead of `source_rows`, as `source_rows` was already in starting_stock.  
  - *Evidence*: Trajectory R20 included `source_rows` in starting_stock, but `map_lines` was used, suggesting potential redundancy.  
- **Omission of Aggregation**: If the deliverable does not require totals, `aggregate` might be unnecessary.  
  - *Evidence*: Trajectory R20 included `aggregate`, but publication failed, leaving ambiguity.  

---

#### **Evidence-Ruled Out**  
- **Premature Publication**: Publishing before `map_lines` or `aggregate` would fail, as these steps are prerequisites.  
  - *Evidence*: Trajectory R20 published after `aggregate`, but the task failed, indicating incomplete processing.  
- **Redundant Expansions**: Expanding `store` or other groups is unnecessary if the deliverable does not require store-level data.  
  - *Evidence*: Trajectory R20 expanded `period` and `account`, but not `store`, aligning with the target's focus on period/store.  

---

#### **Unresolved Cases**  
- **Correct Output**: Whether `mapped_rows` or `source_rows` is the required deliverable.  
  - *Observation*: The target specifies "original posting per row with period, store, source account," which aligns with `mapped_rows` (post-mapping).  
- **Publication Conditions**: Why `publish` failed despite `mapped_rows` and `store_totals` being available.  
  - *Observation*: The terminal task_success is false, suggesting missing outputs (e.g., `source_rows` not fully processed).  

---

#### **Applicability Constraints**  
- This skill applies only when the deliverable requires structured data (e.g., `mapped_rows`) and aggregation.  
- It does not apply to deliverables that omit mapping or totals (e.g., raw `source_rows`).  

#### **Citations**  
- Trajectory ID: `R20` (failed publication after `aggregate`).  
- Observations: `mapped_rows`, `store_totals`, and `source_rows` were available, but publication failed.
</trajectory_skill>