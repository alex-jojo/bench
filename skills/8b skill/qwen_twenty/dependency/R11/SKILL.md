<trajectory_skill id="R01">


### Provisional Skill: Account Expansion for Required Output  
**Rule:** When the required output is `account_expanded`, the operation `expand_account` must be executed to produce it.  
**Applicability:** This rule applies in cases where the target deliverable explicitly requires the `account_expanded` output, as demonstrated in trajectory R01.  
**Observations:**  
- The `expand_account` tool directly generates `account_expanded` (step 2), which satisfies the work order's requirement (target: "Hand off the worksheet with the original source account codes materialized").  
- The trajectory successfully publishes the worksheet after `expand_account` (step 4), confirming `account_expanded` meets the deliverable criteria.  
**Untested Possibilities:**  
- Other tools (e.g., `load_dictionary`, `map_lines`) might interact with `account_expanded` in different workflows, but this example does not explore such dependencies.  
**Ruled Out:**  
- Expanding other groups (`period_expanded`, `store_expanded`) is unnecessary here, as the required output was achieved without them.  
**Limitation:** This rule is context-specific to the "account_expanded" output and does not generalize to all scenarios. Alternative paths (e.g., using `index_accounts` or `aggregate`) may be valid in other cases.  

**Citation:** Trajectory R01 (step 2–4) confirms `expand_account` produces `account_expanded` and enables publication.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Direct Expansion for Store Key Materialization

**Supported Rule:**  
If the required output is `store_expanded`, expanding the store group (`expand_store`) directly produces the necessary output, allowing immediate publication. This avoids unnecessary steps like mapping, indexing, or aggregation.  

**Applicability:**  
Valid when the target deliverable explicitly requires `store_expanded` and no other grouping (e.g., account or period) is needed. The trajectory confirms that `expand_store` generates `store_expanded` as a standalone output.  

**Unresolved Cases:**  
- **Alternative Paths:** Other trajectories might require expanding multiple groups (e.g., `expand_account` first) before `store_expanded`, but this example rules out such dependencies for the stated deliverable.  
- **Resource Constraints:** If work units or calls are limited, premature publication (as in this case) could fail if subsequent steps were required. However, the terminal outcome confirms success here.  

**Observations from Trajectory R02:**  
- `expand_store` (step 3) added `store_expanded` to available outputs, satisfying the target.  
- Publishing immediately after expansion was accepted (`process_score` 1.0), indicating no missing prerequisites.  
- The example does not test scenarios requiring additional steps (e.g., `map_lines` or `aggregate`), so their necessity remains unconfirmed.  

**Caveat:**  
This rule applies specifically to the "Store handoff" task with the given deliverable. Generalization to other tasks requiring different outputs (e.g., `account_expanded`) would need separate validation.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Direct Expansion for Period Key Materialization**

**Supported Rule:**  
If the required output is `period_expanded`, expanding the `period` group directly is sufficient to achieve the deliverable. This is confirmed by the trajectory where expanding `period` (step 3) immediately produced the required output, enabling successful publication (step 4).  

**Applicability:**  
This rule applies when the target is to materialize the `period` key on worksheet records. The trajectory demonstrates that expanding `period` alone satisfies the requirement, without needing to expand other groups like `account` or `store` (though they were expanded in this case, their necessity is untested).  

**Unresolved Cases:**  
- **Untested Possibility:** Expanding `account` or `store` groups might be required in other scenarios (e.g., if dependencies exist between groups).  
- **Evidence Rules Out:** The trajectory shows that expanding `period` alone suffices for the stated deliverable, so additional expansions are not mandatory in this context.  

**Observations:**  
- The `period_expanded` output was achieved in step 3, directly after expanding the `period` group.  
- Publication succeeded in step 4, confirming the worksheet met the target.  
- The trajectory used 4 calls (minimum required), validating efficiency.  

**Alternative Explanations:**  
- Expanding `account` and `store` might have been part of a broader workflow, but the evidence does not confirm their necessity for this specific deliverable.  
- The success of this trajectory does not generalize to all cases, as other workflows might require additional steps.  

**Citation:**  
Trajectory `R03` (ID: "ledger-r11-training-03") demonstrates that expanding `period` directly leads to a valid publication, supporting this skill.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Direct Indexing with Pre-Attached Dictionary  
**Supported Rule**: If the `dictionary_attached` output is already present and the `base_worksheet` exists, calling `index_accounts` directly produces the required `account_index` output, enabling immediate publication.  
**Applicability**: Valid when the starting stock includes `dictionary_attached` and no additional grouping expansions (e.g., `expand_account`, `expand_period`) are needed.  
**Unresolved Case**: If the dictionary were missing, `load_dictionary` would be required first, but this trajectory does not test that scenario.  
**Observations**:  
- Trajectory `R04` successfully achieved the goal with `index_accounts` alone, bypassing expansion/mapping steps.  
- The evidence rules out the necessity of intermediate expansions for this specific deliverable.  
- Alternative explanations (e.g., requiring expansions) remain possible but are not validated here.  

**Caveat**: This rule is instance-specific; other workflows may require additional steps depending on data structure or tool dependencies.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Mapping Line Assignment Requires Indexing and Period Expansion

**Supported Rules:**  
1. **Index Accounts First:** To produce `mapped_rows`, the `index_accounts` tool must be used first to create the `account_index` prerequisite. This is confirmed by the trajectory, where `index_accounts` (step 1) was executed before `map_lines` (step 3), and its output was critical for subsequent steps.  
2. **Expand Period Group:** The `expand_period` tool must be applied to generate `period_expanded` before `map_lines`, as the trajectory includes this step (step 2) and the `mapped_rows` output depends on period data.  
3. **Direct Mapping to Mapped Rows:** Once `account_index` and `period_expanded` are available, `map_lines` can directly produce `mapped_rows` (step 3), which satisfies the work order’s target.  
4. **Publish Final Output:** After `mapped_rows` is generated, `publish` (step 4) is required to submit the deliverable, as the terminal outcome confirms publication acceptance.  

**Applicability:**  
This sequence is valid for work orders requiring `mapped_rows` as the deliverable, provided the initial `starting_stock` includes `account_expanded` and `store_expanded` (as in this case). It assumes the need to expand period groups when mapping lines, which aligns with the trajectory’s success.  

**Unresolved Cases:**  
- **Alternative Expansions:** The trajectory does not test expanding `store` or re-expanding `account`, though these might be required in other configurations. The evidence does not rule out their necessity in different scenarios.  
- **Missing Prerequisites:** If `account_index` or `period_expanded` is absent, `map_lines` fails (as per the tool’s rule that missing prerequisites void the candidate). This was avoided in the trajectory.  

**Citation:**  
Trajectory `R05` (synthetic) demonstrates this sequence as optimal (4 calls, success). The `mapped_rows` output was achieved via `index_accounts → expand_period → map_lines → publish`.  

**Note:** This skill is provisional and applies to cases where period expansion is explicitly needed. Other workflows may require different steps, but this sequence is validated here.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rule**: When the target deliverable is `mapped_rows` (original postings with reporting lines), the sequence `load_dictionary → index_accounts → map_lines → publish` is sufficient if the starting_stock includes pre-expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  
- **Applicability**: Valid when the supplier’s batch already contains required expanded groups and the dictionary is not yet attached.  
- **Observations**:  
  - `load_dictionary` (Step 1) attaches the dictionary, enabling `index_accounts` (Step 2) to link source accounts to supplier keys.  
  - `map_lines` (Step 3) generates `mapped_rows`, fulfilling the deliverable.  
  - `publish` (Step 4) accepts the worksheet as valid, confirming no further processing is needed.  
- **Untested Possibility**: If pre-expanded groups were missing, steps like `expand_account` might be required, but this trajectory rules out such a need.  
- **Alternative Explanation**: The absence of `expand_account`/`expand_period` in the tool order suggests these were already available in `starting_stock`, avoiding redundant calls.  

**Citation**: Trajectory `R06` (terminal `task_success`: true, `minimum_total_calls`: 4, `actual_calls`: 4).
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Sequential Processing for Store Totals  
**Rule:** To produce `store_totals` for the deliverable, the sequence **`index_accounts` → `map_lines` → `aggregate` → `publish`** is required. This order ensures prerequisite outputs (`account_index`, `mapped_rows`) are available before aggregation.  

**Observations:**  
- **Trajectory R07** validates this sequence:  
  - `index_accounts` (Step 1) creates `account_index`, enabling mapping.  
  - `map_lines` (Step 2) generates `mapped_rows`, linking postings to reporting lines.  
  - `aggregate` (Step 3) produces `store_totals` using grouped keys (period, store).  
  - `publish` (Step 4) submits the completed worksheet.  
- All steps succeeded without voiding the candidate, confirming the sequence is valid.  

**Unresolved Cases:**  
- **Alternative orderings** (e.g., expanding groups before indexing) are untested but likely unnecessary, as initial `starting_stock` already includes `store_expanded`.  
- **Missing prerequisites** (e.g., `dictionary_attached`) are ruled out, as the trajectory assumes it is already present.  

**Applicability:** This sequence applies when `starting_stock` includes `source_rows`, `account_expanded`, `period_expanded`, `store_expanded`, and `dictionary_attached`. It assumes no additional expansions or mappings are required.  

**Caveat:** A single trajectory cannot confirm this is the *only* valid sequence, but it is optimal for the given conditions.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill:  
**"Expanding account, store, and period groups is necessary to unlock source_rows for publication when the required deliverable is source_rows with associated metadata."**  

---

### Observations & Applicability:  
1. **Key Dependency**: The trajectory (R08) shows that expanding `account`, `store`, and `period` groups sequentially made `source_rows` available in the worksheet. This aligns with the target requirement to deliver "one original posting per row with period, store, source account, and signed amount."  
2. **Publication Timing**: Publishing was successful after these expansions, indicating that `source_rows` became a valid deliverable once the groups were expanded.  
3. **Excluded Tools**: The trajectory did not use `map_lines` or `aggregate`, suggesting that mapping or aggregation was unnecessary for this specific deliverable. This rules out the need for those tools in this context.  

---

### Unresolved Cases:  
- **Alternative Explanation**: If `source_rows` required mapping (e.g., via `map_lines`), this trajectory might have failed. However, the success of publication without mapping suggests that `source_rows` were already structured in the base worksheet or derived from expansions.  
- **Generalization Limitation**: This rule applies to cases where `source_rows` are pre-structured and metadata (period, store) is accessible via group expansions. It does not establish a universal rule for all workflows.  

---

### Citation:  
Trajectory **R08** demonstrates that expanding `account`, `store`, and `period` groups unlocks `source_rows` for publication, with no need for `map_lines` or `aggregate`. This supports the skill but does not invalidate other workflows requiring additional steps.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment for Batch Handoff  
**Supported Rule**: When the required output is `dictionary_attached` and the worksheet lacks it, the `load_dictionary` tool must be used to attach the account dictionary. This step is critical for fulfilling the work order's target deliverable.  
**Applicability**: Valid in cases where the initial `starting_stock` does not include `dictionary_attached`, and the required output explicitly demands it (e.g., "Dictionary handoff" tasks).  
**Unresolved Cases**:  
- **Untested Possibility**: Could `dictionary_attached` be achieved via an alternative tool or pre-existing data? The evidence does not rule this out, as the trajectory assumes the dictionary is supplied but not yet attached.  
- **Evidence Rules Out**: Other tools (e.g., `expand_account`, `map_lines`) cannot produce `dictionary_attached`. The trajectory confirms `load_dictionary` is the sole pathway to this output.  
**Observations**:  
- Trajectory `R09` successfully achieved the goal by applying `load_dictionary` (step 3), followed by `publish` (step 4). The publication was accepted, validating the correctness of this sequence.  
- The initial `starting_stock` included `base_worksheet`, `account_expanded`, and `store_expanded`, but not `dictionary_attached`, necessitating the explicit load.  
**Limitation**: This example does not establish an "always" rule. Other work orders might require additional steps (e.g., `index_accounts` or `map_lines`) depending on deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**Rule**: To produce `mapped_rows`, expand the period group (`expand_period`) and build the account index (`index_accounts`) before applying `map_lines`.  
**Applicability**: This sequence is required when the target output is `mapped_rows` and the initial worksheet lacks `period_expanded` or `account_index`.  
**Unresolved Cases**:  
- **Alternative Prerequisites**: Could `store_expanded` (from `expand_store`) be a prerequisite for `map_lines` in other scenarios? The evidence from this trajectory does not confirm or deny this, as `store_expanded` was available but not directly used in the mapping step.  
- **Order Dependency**: The trajectory shows `expand_period` precedes `index_accounts`, but the tool descriptions do not specify dependencies between these steps. Other sequences might be valid.  

**Observations**:  
- **Supported by R10**: The trajectory successfully generated `mapped_rows` after `expand_period` and `index_accounts`, confirming these steps are necessary.  
- **Rules Out**: No evidence suggests `expand_store` is required for `map_lines` in this case, as it was not used in the critical path.  
- **Limitation**: A single trajectory cannot establish universal rules; other workflows might require additional steps.  

**Caveat**: This skill applies to the recorded conditions but does not preclude alternative workflows in different contexts.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Expansion Order Dependency  
**Supported Rule**: Expanding a store group (`expand_store`) requires prior expansion of an account group (`expand_account`) or period group (`expand_period`) to avoid irreversible failure.  
**Applicability**: This rule applies when the target output includes `store_expanded`, and the worksheet lacks prerequisite expansions (e.g., `account_expanded` or `period_expanded`).  
**Observations**:  
- Trajectory R11 failed at `expand_store` (Step 4) due to an irreversible failure, indicating missing prerequisites.  
- The initial available outputs included `base_worksheet` but not `account_expanded` or `period_expanded`, suggesting the sequence `expand_account`/`expand_period` must precede `expand_store`.  
**Untested Possibility**: Alternative prerequisites (e.g., `dictionary_attached` or `account_index`) might indirectly enable `expand_store`, but the evidence rules out this path in this case.  
**Alternative Explanation**: The failure could stem from unmet resource constraints (e.g., work units) rather than expansion order, but the trajectory’s `remaining_calls` and `work_units` suggest sufficient resources.  
**Caveat**: A single failure does not confirm a universal rule; further testing with varied sequences is required.  

*Cited Trajectory*: R11 (step 4 failure, terminal `scrapped` status).
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dependency on Dictionary Attachment for Indexing

**Supported Rule:**  
The `index_accounts` tool requires the `dictionary_attached` output as a prerequisite. Failure to attach the dictionary before invoking `index_accounts` results in an irreversible failure, as evidenced by the voided candidate in trajectory R12.

**Applicability:**  
This rule applies when the target deliverable is `account_index`, and the `index_accounts` tool is used. The dictionary must be attached via `load_dictionary` prior to executing `index_accounts`.

**Observations:**  
- In trajectory R12, `index_accounts` failed with a "candidate_void" status after step 4, despite `source_rows` being available.  
- The `dictionary_attached` output was not present in the worksheet at the time of the failed step, confirming the dictionary was unattached.  
- The failure rules out the possibility of executing `index_accounts` without `dictionary_attached` in this context.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `index_accounts` succeed if `source_rows` were incomplete or malformed? The trajectory does not provide evidence, as `source_rows` was available.  
- **Alternative Explanation:** The failure might also depend on unobserved prerequisites (e.g., specific data formats in `source_rows`), but the evidence directly attributes the failure to missing `dictionary_attached`.  

**Citation:**  
Trajectory R12 (step 4) demonstrates that `index_accounts` cannot complete without `dictionary_attached`, as the operation was voided when the dictionary was absent.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Expand Groups in Outermost Order  
**Rule**: To expand a group, it must be the outermost remaining group in the worksheet hierarchy. Expanding a non-outermost group voids the candidate and fails.  
**Applicability**: This rule applies when the target group (e.g., `period_expanded`) is not the outermost exposed group. Pre-requisite expansions (e.g., `store_expanded`, `account_expanded`) must be completed first to expose nested groups.  
**Unresolved Cases**: If a group is not exposed (e.g., nested within another group), expanding it may fail regardless of order. Further steps (e.g., `expand_store`) may be required before expanding period.  
**Evidence**: Trajectory `R13` failed when `expand_period` was attempted after `expand_account`, as the period group was not outermost. The system voided the candidate, confirming the rule.  
**Alternative**: The failure might also stem from missing prerequisites (e.g., `store_expanded`), but the terminal observation explicitly attributes the failure to the candidate being voided, supporting the outermost-group rule.  

**Citation**: Trajectory `R13` (step 4) voided the candidate during `expand_period`, confirming that non-outermost expansions fail.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: **Avoid Redundant Tool Application When Outputs Are Already Available**

**Supported Rules:**  
- If an output (e.g., `dictionary_attached`) is already listed in `available_outputs` or `starting_stock`, applying the corresponding tool (e.g., `load_dictionary`) will cause an irreversible failure.  
- This applies specifically to tools that depend on pre-existing outputs, such as `load_dictionary` when the dictionary is already attached.  

**Applicability:**  
- Valid in cases where `starting_stock` or prior steps ensure the output is already present.  
- **Not universally applicable** to all tools; depends on the specific output and tool interaction.  

**Unresolved Cases:**  
- If the `dictionary_attached` output is not in `starting_stock` but becomes available via another tool (e.g., `index_accounts`), the rule may not apply.  
- The failure in this case (trajectory R14) does not confirm that `load_dictionary` is always unnecessary, only that it is redundant here.  

**Observations:**  
- Trajectory R14 shows that `load_dictionary` caused a failure after `dictionary_attached` was already in `starting_stock`.  
- The `inspect` step confirmed `dictionary_attached` was available before the failed `load_dictionary` call.  

**Caveats:**  
- A single example (R14) does not establish a "never" rule. Other workflows might require `load_dictionary` if the dictionary is not pre-attached.  
- The failure here highlights the importance of checking `available_outputs` before applying tools that depend on pre-existing state.  

**Citation:**  
- Trajectory ID: `R14` (failed due to redundant `load_dictionary` call).  
- Observations: `dictionary_attached` was in `starting_stock`, yet `load_dictionary` was applied, leading to a void.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill:  
**Rule:** `map_lines` requires `source_rows` as a prerequisite. If `source_rows` are not available, invoking `map_lines` results in an irreversible failure.  
**Applicability:** This rule applies when the available outputs do not include `source_rows`, as demonstrated in trajectory R15.  
**Unresolved Case:** The absence of `source_rows` in the starting_stock suggests a dependency gap, but the trajectory does not confirm whether `source_rows` could be generated via an untested tool (e.g., an implicit expansion or transformation).  
**Observations:**  
- Trajectory R15 failed at `map_lines` (step 4) due to missing `source_rows` (initially absent from `starting_stock`).  
- `index_accounts` (step 2) succeeded but did not resolve the `source_rows` dependency.  
- The terminal outcome confirms the failure to meet the required output `store_totals` due to the voided candidate.  

**Alternative Explanations:**  
- `source_rows` might be implicitly derived from `base_worksheet` or another unlisted tool, but this is untested.  
- The order could have been completed via a different sequence (e.g., skipping `map_lines` if `store_totals` can be aggregated directly from `base_worksheet`), though the tool descriptions do not confirm this.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Dependency on `account_index` for `map_lines` Success**

**Established Observations:**  
In trajectory R16, the attempt to execute `map_lines` resulted in a candidate void, terminating the work order. This failure occurred despite the presence of `source_rows` (added via `expand_period`) and `dictionary_attached` (added via `load_dictionary`). The absence of `account_index` (a prerequisite for `map_lines`, as implied by the tool's purpose of linking accounts to supplier records) was likely the root cause. The evidence rules out the possibility that `map_lines` could succeed without `account_index` in this context.

**Unresolved Cases:**  
- **Alternative Prerequisite:** While `account_index` is a logical prerequisite for `map_lines`, the tool's description does not explicitly state this dependency. Other untested possibilities include missing intermediate outputs (e.g., `period_expanded` or `store_expanded`) or conflicts with existing worksheet state.  
- **Tool Behavior Variability:** The failure could stem from irreversible processing rules (e.g., duplicate operations) rather than missing prerequisites, though the observed outcome aligns with the former.  

**Applicability:**  
This skill applies to workflows requiring `map_lines` where `account_index` is not yet generated. It does not establish an absolute rule but highlights a critical dependency in this instance.  

**Caveats:**  
A single trajectory cannot confirm universal rules. Other cases may involve different prerequisites or resolve this issue through alternative steps (e.g., reordering `index_accounts` before `map_lines`).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Dependency Ordering for Aggregation**

**Supported Rules:**  
- **Aggregate** requires **mapped_rows** as a prerequisite.  
- **map_lines** must be executed before **aggregate** to ensure mapped_rows is available.  
- **index_accounts** can be performed early to build account_index, but **map_lines** is critical for downstream aggregation.  

**Applicability:**  
This rule applies when the target deliverable includes **store_totals** (via `aggregate`) and **mapped_rows** (via `map_lines`). It ensures the correct sequence of operations to avoid premature aggregation failures.  

**Unresolved Cases:**  
- The trajectory skips `map_lines`, leading to a failed `aggregate` attempt. This confirms that `aggregate` cannot proceed without `mapped_rows`, but does not test whether alternative paths (e.g., parallel operations) could succeed.  
- The role of `load_dictionary` or `expand_*` tools in enabling `map_lines` remains untested in this context.  

**Observations:**  
- Trajectory R17 failed due to `aggregate` voiding the candidate, likely because `mapped_rows` was missing.  
- `index_accounts` was completed, but `map_lines` was not executed, leaving `mapped_rows` unproduced.  
- The terminal feedback confirms that `aggregate` cannot proceed without `mapped_rows`, ruling out its use before `map_lines`.  

**Caveats:**  
- A single failure does not establish a universal "always" rule. For example, if `mapped_rows` were already present from external data, `aggregate` might succeed without `map_lines`.  
- The sequence `index_accounts → map_lines → aggregate` is optimal, but other valid sequences (e.g., `load_dictionary → map_lines → aggregate`) may also work.  

**Citation:**  
Trajectory R17 (step 4) demonstrates that `aggregate` fails when `mapped_rows` is absent, validating the dependency.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Period Expansion Requirement

**Supported Rule**:  
When the target deliverable requires `period_expanded`, the `expand_period` tool must be executed before publication. This is necessary to materialize the period key on the worksheet records.

**Applicability**:  
This rule applies to work orders where the required output explicitly includes `period_expanded` and the starting_stock does not already contain this output. It is critical in scenarios where the period group is not pre-expanded by the supplier's batch.

**Observations**:  
- Trajectory **R18** failed to produce `period_expanded` because `expand_period` was omitted from the tool sequence. The publication step was rejected due to the missing required output.  
- The available outputs after steps 1–3 included `account_expanded`, `store_expanded`, but not `period_expanded`, confirming that `expand_period` is the sole tool producing this output.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `map_lines` or `aggregate` indirectly enable `period_expanded` via side effects?  
- **Evidence Rules Out**: The tool descriptions explicitly state `expand_period` produces `period_expanded`, and no other tool in the interface generates this output.  

**Alternative Explanations**:  
- If the supplier's batch already included `period_expanded`, this rule would not apply. However, the starting_stock in this case does not list it.  
- A missing prerequisite (e.g., unexpanded period group) could prevent `expand_period` from succeeding, but this is unrelated to the rule's validity.  

**Citation**: Trajectory ID `R18` (synthetic, publication rejected due to missing `period_expanded`).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Account Index Generation Requires Explicit Tool Invocation**

**Supported Rules:**  
1. **Mandatory Tool Use:** The `index_accounts` tool must be explicitly called to produce the `account_index` output, as it is the only tool described to build the required batch index.  
   - **Applicability:** When the deliverable requires linking source accounts to supplier record keys (e.g., "Deliver the batch index..."), `index_accounts` is the sole valid tool for this task.  
   - **Evidence:** The trajectory failed to call `index_accounts`, resulting in `account_index` being absent from `available_outputs` at publication.  

2. **Prerequisite Validation:** The `index_accounts` tool may depend on prior steps like `load_dictionary` or `expand_account` to ensure data readiness.  
   - **Applicability:** If `dictionary_attached` or `account_expanded` is a prerequisite, these must be completed before invoking `index_accounts`.  
   - **Evidence:** The trajectory included `account_expanded` in `starting_stock` but omitted `load_dictionary`, which could be a hidden dependency.  

**Unresolved Cases:**  
- **Alternative Dependency Paths:** The trajectory’s failure could stem from missing prerequisites (e.g., `dictionary_attached`) rather than the absence of `index_accounts`. However, the tool’s description does not explicitly state dependencies, leaving this unresolved.  
- **Tool Order Flexibility:** While `index_accounts` is required, the order of operations (e.g., expanding groups vs. loading dictionaries) may vary without affecting correctness, as per the instruction to reorder independent operations.  

**Excluded Possibility:**  
- **Publication Without Index:** The trajectory’s failed publication was not due to a missing `account_index` but explicitly confirmed by the absence of this output. Thus, publication cannot succeed without completing `index_accounts`.  

**Citation:**  
- Trajectory ID: `R19` (failed publication due to missing `account_index`).  
- Observations: `account_index` was never generated, and `index_accounts` was not invoked.  

This skill applies to instances requiring the `account_index` deliverable but does not generalize to other outputs like `store_totals` or `mapped_rows`.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**Ensure required outputs are fully processed and available before publication.**  

#### Observations:  
- The trajectory shows that **`source_rows`** was listed as an available output after step 3 (`expand_period`), but the final publication was rejected.  
- The **required deliverable** (`source_rows`) was not explicitly used in subsequent steps (e.g., `map_lines` produced `mapped_rows`, and `aggregate` generated `store_totals`).  
- The **publication rejection** suggests that the deliverable (`source_rows`) was either not properly prepared, incomplete, or not aligned with the work order's requirements.  

#### Distinguished Cases:  
- **Untested possibility**: The `source_rows` might have been available but required further processing (e.g., mapping or aggregation) to meet the deliverable's specifications.  
- **Evidence rules out**: The `source_rows` was not used in steps that could validate its correctness (e.g., `map_lines` or `aggregate`), implying it may have been incomplete or misaligned with the target format.  

#### Applicability:  
This skill applies when the **required output** must be explicitly generated and validated before publication. It is critical to ensure that all steps leading to the deliverable are completed and that the output matches the work order's specifications.  

#### Unresolved Cases:  
- The trajectory does not clarify why `source_rows` was available but the publication failed, leaving ambiguity about whether the output was incomplete or improperly formatted.  
- The role of `expand_period` in generating `source_rows` (despite its tool description) remains unverified, suggesting a potential dependency or tool behavior not explicitly documented.  

#### Citation:  
Trajectory `R20` (synthetic) shows `source_rows` as available but publication rejected, highlighting the need to validate outputs before finalizing.
</trajectory_skill>