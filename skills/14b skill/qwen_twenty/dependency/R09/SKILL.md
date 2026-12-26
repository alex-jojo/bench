<trajectory_skill id="R01">


### Provisional Skill: Expand Store Group for Store Key Materialization

**Supported Rule**:  
When the required deliverable is `store_expanded` (e.g., "Hand off the worksheet with the store key materialized on its records"), **expanding the store group** using `expand_store` is sufficient to generate the needed output. This is evidenced by trajectory **R01**, where `expand_store` was called once, producing `store_expanded` in the available outputs, followed by a successful `publish`.

**Applicability**:  
- **Observations**: In R01, `store_expanded` was initially missing but became available after `expand_store` was executed. The subsequent `publish` succeeded, confirming that the required output was met.  
- **Dependencies**: No other operations (e.g., `map_lines`, `aggregate`) were required for this task, as the deliverable did not involve mapping or aggregation.  

**Unresolved Cases**:  
- **Untested Possibilities**: The trajectory does not rule out scenarios where additional steps (e.g., `load_dictionary` or `index_accounts`) might be required if the worksheet lacked account-related metadata.  
- **Limitations**: This rule applies only when `store_expanded` is the sole required output and no nested group expansions (e.g., `expand_account`, `expand_period`) are mandated. A single example cannot confirm universal applicability.  

**Alternative Explanations**:  
- If the worksheet already contained `store_expanded` via the supplier’s batch, skipping `expand_store` might be valid. However, R01 explicitly required generating it, so the skill emphasizes proactive expansion.  

**Cited Evidence**:  
- Trajectory R01: `expand_store` → `store_expanded` → `publish` (success).  
- Terminal outcome: `task_success` with `correct_submission` after `store_expanded` was available.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Period Expansion for Materialized Keys

**Supported Rule**:  
When the required output is `period_expanded` (e.g., to materialize the period key on records), **expanding the period group** using `expand_period` is necessary. This step was critical in trajectory **R02** to fulfill the work order's target, as confirmed by the successful publication after `period_expanded` was achieved.

**Applicability**:  
- This rule applies when the deliverable explicitly requires `period_expanded` and the worksheet lacks this output initially (as in R02).  
- The `expand_period` tool must be applied **after** any prerequisites (e.g., `expand_store` in R02) if dependencies exist, though the trajectory does not confirm strict ordering beyond the required output.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_period` be skipped if another operation (e.g., `aggregate` or `map_lines`) indirectly materializes the period key? The evidence does not rule this out.  
- **Evidence-Ruled-Out Possibility**: The trajectory confirms that **failing to expand the period group** (e.g., skipping `expand_period`) would prevent meeting the required output, as the work order ended successfully only after `period_expanded` was achieved.  

**Alternative Explanations**:  
- The `expand_store` step in R02 might have been a preparatory action for subsequent operations, but the trajectory does not confirm it as a prerequisite for `expand_period`.  
- The `inspect` step (Step 1) may have been used to verify initial state, but no explicit dependency on its output was observed in the subsequent steps.  

**Caveat**:  
A single example (R02) cannot establish an "always" rule. Future tasks may require testing if `expand_period` can be bypassed when the period key is already materialized via other means.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: Expand Account Group to Materialize Source Accounts

**Supported Rule**:  
To produce the required output `account_expanded` (materializing original source account codes), the `expand_account` tool must be applied. This directly generates the target output and satisfies the task's deliverable.

**Applicability**:  
- Observed in trajectory **R03**, where `expand_account` was executed in step 3, producing `account_expanded` and enabling successful publication.  
- The task required `account_expanded` as the deliverable, and this step was sufficient to meet it.  

**Unresolved Cases**:  
- The necessity of prior expansions (`expand_store`, `expand_period`) is untested. While they were performed in this trajectory, the task could potentially succeed with `expand_account` alone if those steps were not prerequisites.  
- Alternative explanations: The worksheet might require hierarchical expansion (e.g., store → period → account), but the public interface does not explicitly enforce such dependencies.  

**Preserved Alternatives**:  
- If `expand_account` alone suffices, earlier expansions may be optional.  
- If the worksheet’s structure requires sequential expansion, the observed order (store → period → account) might be mandatory, but this remains unproven.  

**Observations**:  
- Trajectory **R03** confirms `expand_account` is a valid path to `account_expanded`.  
- No evidence rules out the possibility of skipping prior expansions.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: Dictionary Attachment for Batch Handoff

**Supported Rule**:  
When the required deliverable is `dictionary_attached` and it is missing from the worksheet, use the `load_dictionary` tool to attach the supplied account dictionary. This action fulfills the handoff requirement without unnecessary steps.

**Applicability**:  
- **Observations**: Trajectory R04 confirmed that `load_dictionary` successfully produced `dictionary_attached` when it was initially missing. Inspection steps validated the absence of the dictionary before the action and its presence afterward.  
- **Dependencies**: No prerequisites (e.g., expansions or mappings) were required for this task. The `load_dictionary` tool is independent of other operations like `expand_account` or `map_lines`.

**Unresolved Cases**:  
- **Untested Possibility**: If the dictionary were already attached via a supplier-provided batch, `load_dictionary` would be redundant and void the candidate.  
- **Evidence-Ruled-Out Possibility**: Steps involving `aggregate`, `expand_*`, or `map_lines` are unnecessary here, as the deliverable does not require processing beyond dictionary attachment.

**Alternative Explanations**:  
- The task could theoretically fail if `load_dictionary` were applied without confirming the dictionary’s absence (wasting a call). However, inspection steps (as in R04) ensure this is avoided.  

**Trajectory Reference**:  
- R04: `load_dictionary` was the sole required processing step to achieve `dictionary_attached`, validated by inspection and successful publication.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Work Order `ledger-r09-training-05`

**Supported Rule:**  
To deliver `mapped_rows` (reporting-line detail), **load the account dictionary**, **expand the account group** (to expose `source_rows`), and **apply `map_lines`**. Publication succeeds once `mapped_rows` is available.

**Applicability:**  
- **Required Prerequisites:**  
  - `dictionary_attached` (via `load_dictionary`).  
  - `source_rows` (via `expand_account`).  
  - `account_index` (supplied in `starting_stock`).  

- **Sequence:**  
  1. Load the dictionary (`load_dictionary`).  
  2. Expand the account group (`expand_account`) to unlock `source_rows`.  
  3. Map lines (`map_lines`) to produce `mapped_rows`.  
  4. Publish when `mapped_rows` is present.  

**Unresolved Cases:**  
- **Untested Possibility:** If `source_rows` were already present in `starting_stock`, `expand_account` might be unnecessary.  
- **Evidence-Ruled-Out Case:** `expand_account` is required if `source_rows` are missing (as in this trajectory).  

**Observations from Trajectory R05:**  
- `source_rows` became available after `expand_account` was applied.  
- `map_lines` succeeded only after `source_rows` were exposed.  
- Publication was accepted immediately after `mapped_rows` was produced.  

**Alternative Explanations:**  
- If `source_rows` were preloaded (not in `starting_stock`), `expand_account` might not be needed.  
- `load_dictionary` might be optional if the workbook already contains the dictionary, but this case required it.  

**Cited Trajectory:** R05 (terminal task success, 4 optimal calls).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Index, Load, Map, Publish Sequence for Reporting-line Detail**

**Supported Rule**:  
When the required deliverable is *mapped_rows* (assigning reporting lines to postings), the necessary steps are:  
1. **Index accounts** (`index_accounts`) to link source accounts to supplier records.  
2. **Load the dictionary** (`load_dictionary`) to attach the account dictionary to the workbook.  
3. **Map lines** (`map_lines`) to assign reporting lines to source postings.  
4. **Publish** (`publish`) once `mapped_rows` is available.  

**Applicability**:  
This sequence applies when:  
- `source_rows` is present (as in starting_stock).  
- `account_index` and `dictionary_attached` are prerequisites for `map_lines`.  
- No prior expansions (e.g., `account_expanded`, `period_expanded`) are required for mapping.  

**Observations from Trajectory R06**:  
- `index_accounts` and `load_dictionary` were required to enable `map_lines`.  
- `map_lines` produced `mapped_rows`, satisfying the deliverable.  
- Publication succeeded after these steps, confirming the workflow.  

**Untested Possibilities**:  
- Could `map_lines` bypass `index_accounts` if `account_index` was pre-existing? (Not ruled out here.)  
- Might `load_dictionary` be optional if the dictionary was already attached? (Ruled out here, as `dictionary_attached` was initially missing.)  

**Reservations**:  
This rule is provisional and specific to this instance. Alternative paths (e.g., reusing prior expansions or pre-indexed data) may exist in other cases.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Optimal Workflow for Store Close Schedule

**Supported Rules:**
- **Load dictionary first** to attach the account dictionary, enabling subsequent mapping operations.  
- **Map lines** to generate `mapped_rows` as a prerequisite for aggregation.  
- **Aggregate** directly to produce `store_totals` if `mapped_rows` and grouping keys are already available (no need to expand groups).  
- **Publish** immediately after aggregation completes, as the required output (`store_totals`) is met.  

**Applicability:**  
This sequence applies when the starting stock includes `source_rows`, `account_expanded`, `period_expanded`, and `store_expanded`, eliminating the need for expansion steps. The trajectory **R07** confirms this workflow achieves the deliverable in **4 optimal calls** (load, map, aggregate, publish).  

**Unresolved Cases:**  
- **Untested possibilities:** Whether expanding groups (e.g., `expand_store`) could be used as an alternative if `store_expanded` were missing.  
- **Evidence rules out:** The necessity of expanding groups, indexing accounts, or inspecting when starting stock already provides required outputs.  

**Alternative Explanations:**  
Other orderings (e.g., inspecting first) might be valid but were not tested here. The success of R07 depends on the assumption that `mapped_rows` and grouping keys are sufficient for aggregation without further expansion.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expand Account Group to Unlock Source Rows

**Observations:**  
In trajectory R08, expanding the account group (`expand_account`) was critical to generate `source_rows`, which is explicitly required for the deliverable ("Deliver one original posting per row..."). The `source_rows` output became available only after `expand_account` was executed (step 3), and the successful publication (step 4) depended on this output being present. The prior expansions of `store` and `period` groups (`expand_store`, `expand_period`) prepared structural prerequisites but did not directly produce the required `source_rows`.

**Supported Rule:**  
Expanding the account group is necessary to unlock `source_rows` when it is a required output. This step must occur before publication.

**Applicability:**  
This rule applies when the deliverable explicitly demands `source_rows` and the worksheet lacks them initially. The order of expansions (e.g., `store` → `period` → `account`) may vary, but `expand_account` must be completed to generate the required data.

**Unresolved Cases:**  
- **Untested Possibility:** Could `source_rows` be generated via a different pathway (e.g., without expanding the account group)?  
- **Evidence-Ruled-Out Case:** The trajectory confirms that `source_rows` is not available in the starting stock and cannot be produced without `expand_account` in this context.  

**Alternative Explanations:**  
Other trajectories might involve different dependencies (e.g., if `source_rows` were preloaded or derived from a different operation). This skill is provisional and context-specific to the observed workflow.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Account Index Handoff Workflow

**Supported Rule**:  
When the deliverable requires an `account_index`, expanding the account group (`expand_account`) is a necessary prerequisite for indexing accounts (`index_accounts`). This sequence was successfully applied in trajectory **R09**, where `expand_account` was performed before `index_accounts`, enabling the required output.

**Applicability**:  
This rule applies when the worksheet lacks `account_expanded` and `source_rows` (as observed in R09's initial state). The `expand_account` operation unlocks these prerequisites, making `index_accounts` viable. The successful publication in R09 confirms this dependency.

**Unresolved Cases**:  
- **Untested Possibility**: Could `load_dictionary` or other operations (e.g., `expand_period`) precede `expand_account` without conflict? The evidence does not rule this out, as the trajectory did not test alternative orders.  
- **Alternative Explanations**: The success in R09 might depend on the supplier's batch already containing account data, which could bypass some dependencies. However, the trajectory explicitly required `account_expanded` to generate `account_index`.

**Caveats**:  
- A single trajectory cannot confirm this as an *always* rule. Other scenarios might require different prerequisites (e.g., if `dictionary_attached` were mandatory).  
- The rule does not address whether `expand_account` is required for other deliverables (e.g., `store_totals`).  

**Trajectory Evidence**:  
- R09: `expand_account` → `index_accounts` → `publish` succeeded.  
- Initial missing outputs included `account_expanded` and `source_rows`, which were resolved by `expand_account`.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Account and Period Expansion for Mapping**

**Supported Rules**  
- **Prerequisite Expansion**: To generate `mapped_rows`, first expand `account` and `period` groups (via `expand_account` and `expand_period`). This unlocks `source_rows` and ensures data alignment for reporting-line assignment.  
- **Dictionary Attachment**: `load_dictionary` must precede `map_lines` to ensure account mappings are valid.  
- **Reuse Existing Outputs**: If `account_index` is in `starting_stock`, skip `index_accounts` (confirmed in this case).  
- **Direct Publication**: After `map_lines` produces `mapped_rows`, `publish` completes the order without requiring aggregation or further expansions.  

**Applicability**  
- This sequence applies when the deliverable is `mapped_rows` and `starting_stock` includes `account_index` and `store_expanded`.  
- Avoids redundant operations like `aggregate` or `expand_store` (not needed here).  

**Unresolved Cases**  
- **Untested Order Variations**: Could `expand_period` and `expand_account` be reversed? (Not ruled out; this trajectory only confirms the observed order.)  
- **Alternative Tools**: Is `load_dictionary` strictly required if `account_index` is already present? (Not tested; this case assumes it is.)  

**Cited Evidence**  
- Trajectory R10 successfully used `expand_account` → `load_dictionary` → `map_lines` → `publish` (steps 3–5).  
- `account_index` was in `starting_stock`, so `index_accounts` was unnecessary.  
- `aggregate` and `expand_store` were unused, as `mapped_rows` met the deliverable.  

**Note**: A single trajectory cannot confirm universal rules (e.g., "always expand account first"), but this pattern is consistent with the observed conditions.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill:  
**"When the required output is `period_expanded`, ensure the period group is exposed and prerequisites (e.g., data structure readiness) are met before invoking `expand_period`. Attempting `expand_period` without these conditions voids the candidate."**

#### Observations from Trajectory R11:  
- The `expand_period` action failed with `candidate_void` after prior steps (`inspect`, `index_accounts`, `load_dictionary`).  
- The worksheet had `base_worksheet`, `account_index`, and `dictionary_attached` available but lacked `period_expanded` (the target output).  
- The failure suggests `expand_period` requires unmet prerequisites (e.g., the period group not being exposed or incomplete data preparation).  

#### Untested Possibilities vs. Ruled-Out Cases:  
- **Ruled out**: Directly invoking `expand_period` without ensuring the period group is exposed or other dependencies (e.g., mapping, store expansion) are resolved.  
- **Untested**: Whether reordering steps (e.g., expanding `store` or `account` first, or mapping lines) would enable `expand_period` to succeed.  

#### Notes:  
- A single failure does not confirm that all `expand_period` attempts will fail, but highlights the need to validate prerequisites.  
- Alternative explanations (e.g., missing `source_rows` for mapping) remain unresolved due to limited trajectory data.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Account Dictionary Attachment Dependency**

**Established Rule**:  
To successfully attach the account dictionary (`dictionary_attached`), the `index_accounts` operation must be completed first to build the account index (`account_index`). This is inferred from the failure of `load_dictionary` in trajectory **R12**, which occurred without prior execution of `index_accounts`, leading to irreversible voiding of the candidate.

**Observations**:  
- In **R12**, `load_dictionary` failed immediately after `expand_account` and `expand_period`, despite `source_rows` being available.  
- The absence of `account_index` in the available outputs suggests that `index_accounts` was never invoked, which may be a prerequisite for `load_dictionary` to function correctly.  
- The terminal outcome confirms that the task failed due to an invalid operation sequence, implying a dependency between `index_accounts` and `load_dictionary`.

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: Attaching the dictionary without first building the account index (`index_accounts`). The evidence from **R12** explicitly invalidates this sequence.  
- **Untested**: Whether `load_dictionary` could succeed if `index_accounts` is executed *after* `load_dictionary` (e.g., if the index is not strictly required upfront). This remains unresolved due to insufficient data.  

**Alternative Explanations**:  
- The failure in **R12** might stem from missing prerequisites unrelated to `index_accounts` (e.g., incomplete expansions or unmet resource constraints). However, the trajectory’s step order and the explicit voiding of the candidate strongly implicate the absence of `account_index` as the root cause.  

**Applicability**:  
This rule applies to tasks requiring `dictionary_attached` when `account_index` is not pre-supplied. Future workflows should prioritize `index_accounts` before `load_dictionary` to avoid voiding the candidate.  

**Unresolved Cases**:  
- Whether `load_dictionary` can bypass `index_accounts` under different conditions (e.g., if the dictionary is pre-linked).  
- Whether other operations (e.g., `map_lines`) might indirectly enable `load_dictionary` without `index_accounts`.  

**Cited Trajectory**:  
- **R12**: `load_dictionary` failure after `expand_account` and `expand_period`, with no prior `index_accounts`.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Prerequisite Validation for Expansion Operations

**Supported Rule**:  
To successfully execute `expand_account`, the prerequisite `source_rows` must be available on the worksheet. This is inferred from the failure of step 4 in trajectory R13, where `expand_account` caused a voided candidate. The absence of `source_rows` in the initial `available_outputs` (observed in step 1) and the lack of prior `map_lines` execution (which produces `mapped_rows` replacing `source_rows`) suggests this dependency.

**Applicability**:  
- **Required for `expand_account`**: Ensure `source_rows` exists via `map_lines` before invoking `expand_account`.  
- **Irrelevant expansions**: Expanding other groups (e.g., `expand_store`) does not fulfill prerequisites for `expand_account` (observed in R13: `expand_store` succeeded but `expand_account` failed).

**Unresolved Cases**:  
- **Alternative pathway**: Could `load_dictionary` or `index_accounts` indirectly enable `expand_account`? Unconfirmed; no evidence in R13 links these tools to `source_rows` availability.  
- **Order independence**: Might `expand_account` succeed if `source_rows` is generated later? Unruled out by evidence but contradicted by R13’s failure after `expand_store`.

**Observations Cited**:  
- R13 step 1: `available_outputs` lacked `source_rows`.  
- R13 step 4: `expand_account` voided the candidate, indicating a missing prerequisite.  

**Conclusion**:  
Prioritize `map_lines` to generate `mapped_rows` (replacing `source_rows`) before attempting `expand_account`. Avoid assuming expansions of unrelated groups (e.g., `expand_store`) fulfill prerequisites.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Avoid Reapplying Preexisting Outputs

**Supported Rule**:  
If an output is already present in `starting_stock`, reapplying its generation via processing (e.g., `index_accounts` for `account_index`) voids the candidate and ends the order. This is evidenced by **trajectory R14**, where `index_accounts` failed after `account_index` was already in `starting_stock`, causing irreversible failure.

**Applicability**:  
This rule applies when any tool is used to generate an output that is already explicitly listed in `starting_stock`. The system treats such outputs as precommitted, and reprocessing them is invalid.

**Unresolved Cases**:  
- Whether other operations (e.g., `expand_account`, `map_lines`) might also fail if their prerequisites are implicitly satisfied but not explicitly listed in `starting_stock`.  
- Whether `index_accounts` could succeed if `account_index` was generated dynamically during the order (not preloaded).  

**Observations from R14**:  
- `account_index` was in `starting_stock`, but `index_accounts` was applied anyway, leading to void.  
- `expand_store` succeeded, adding `store_expanded`, but this did not prevent the later failure.  

**Alternative Explanations**:  
- The `index_accounts` failure might have been due to missing prerequisites (e.g., unexpanded groups or unmapped rows), but the evidence only confirms the preexisting `account_index` as the direct cause.  

**Actionable Insight**:  
Always check `starting_stock` before applying tools that generate outputs listed there. Prioritize operations that fill missing outputs (e.g., `map_lines` for `mapped_rows`) over redundant ones.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Account Expansion Precedes Mapping

**Supported Rules**  
- **Prerequisite for Mapping**: The `map_lines` tool requires `source_rows` to be available, which are generated by expanding the account group via `expand_account`.  
- **Observational Evidence**: In trajectory **R15**, the agent attempted `map_lines` without first expanding the account group. The `available_outputs` at that step did not include `source_rows`, leading to a `candidate_void` and task failure.  
- **Resource Constraints**: The starting_stock included `account_index` (from the supplier) but not `account_expanded`, which is required to expose `source_rows`.  

**Applicability**  
- **Mandatory Sequence**: To apply `map_lines`, first invoke `expand_account` to generate `account_expanded`, which provides the necessary `source_rows`.  
- **Alternative Paths**: Unconfirmed—could `expand_period` or `expand_store` indirectly expose `source_rows`? Evidence rules this out; `source_rows` are explicitly tied to account expansion in the tool descriptions.  

**Unresolved Cases**  
- **Work Unit Efficiency**: The trajectory used 4 calls but required 5 for success. Could `expand_account` and `map_lines` have been combined with other steps (e.g., `aggregate`) to meet the minimum call threshold? Not tested here.  
- **Dictionary Attachment**: `load_dictionary` was successfully applied, but its interaction with `map_lines` (e.g., resolving reporting lines) remains unverified in this case.  

**Citations**  
- Trajectory **R15**: `map_lines` failed due to missing `source_rows`, which are only produced by `expand_account`.  
- Public interface: `map_lines` requires `source_rows`, and `expand_account` produces `account_expanded` (a prerequisite for `source_rows`).  

**Conclusion**  
Always expand the account group (`expand_account`) before mapping lines (`map_lines`) to ensure `source_rows` are available. This avoids voiding the candidate and meets the dependency chain for aggregation and publication.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill for Work Order Processing

**Supported Rule:**  
When `map_lines` is executed, the `dictionary_attached` output must be present to avoid voiding the candidate. This was observed in trajectory **R16**, where the attempt to call `map_lines` resulted in an irreversible failure (`candidate_void`) after `index_accounts` but before `load_dictionary`. The available outputs at that step included `source_rows` (prerequisite for `map_lines`), but **not** `dictionary_attached`, suggesting the dictionary was untested as a prerequisite.

**Applicability:**  
- **Required Dependency:** If `map_lines` is to be used, `load_dictionary` must be called first to attach the account dictionary, as inferred from the failure in R16.  
- **Alternative Explanations:** The failure could theoretically stem from untested prerequisites (e.g., missing `period_expanded` or `store_expanded`), but these were explicitly present in the initial `starting_stock`. The absence of `dictionary_attached` in available outputs at step 4 directly correlates with the failure, making it the most plausible untested dependency.

**Unresolved Cases:**  
- **Untested Possibility:** The `dictionary_attached` may not be a universal prerequisite for `map_lines` in all work orders. This instance cannot confirm or rule out its necessity in other contexts.  
- **Evidence-Ruled-Out Possibility:** The failure in R16 does not support the claim that `source_rows` was missing or that `index_accounts` was improperly executed, as both were confirmed in the observation.

**Actionable Insight:**  
Always verify the presence of `dictionary_attached` before invoking `map_lines`. If absent, prioritize `load_dictionary` to avoid voiding the candidate. This rule is provisional and derived from a single failure case; further testing is required to confirm its generalizability.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**"Before applying `aggregate` to produce `store_totals`, ensure `map_lines` has been executed to generate `mapped_rows` as a prerequisite."**

---

#### Observations from Trajectory R17:  
1. **Failed Aggregation**: The attempt to use `aggregate` (step 4) voided the candidate because `mapped_rows` (the input required for aggregation) was not present in `available_outputs`.  
2. **Missing Dependency**: The `map_lines` tool, which produces `mapped_rows`, was never invoked. The trajectory only included `load_dictionary` and `inspect`, which do not contribute to the required `mapped_rows` output.  
3. **Irreversible Failure**: Applying `aggregate` without its prerequisite triggered a terminal failure, ending the order.  

---

#### Untested vs. Ruled-Out Possibilities:  
- **Untested**: Whether other operations (e.g., `expand_store`, `index_accounts`) could have indirectly enabled `aggregate` by preparing prerequisites.  
- **Ruled Out**: The assumption that `aggregate` could proceed without `mapped_rows` is invalid, as the tool’s description explicitly requires grouping keys derived from mapped data.  

---

#### Applicability and Alternatives:  
- This rule applies to workflows requiring `store_totals` via `aggregate`.  
- Alternative paths (e.g., reusing existing `mapped_rows` from `starting_stock`) were not tested here but could bypass the need for `map_lines` if preloaded.  

**Cited Trajectory**: R17 (step 4 failure).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Account Expansion Requirement

**Supported Rule:**  
To satisfy the "Account handoff" task (targeting `account_expanded` as the required output), the `expand_account` operation must be executed. Observations from trajectory **R18** confirm that expanding store (`expand_store`) and period (`expand_period`) groups alone are insufficient, as the publication attempt failed despite completing these steps. The terminal outcome explicitly states the required output `account_expanded` was unmet, and the `process_score` of 0.5 indicates partial progress but incomplete fulfillment of task requirements.

**Applicability:**  
This rule applies when the deliverable explicitly requires `account_expanded` (as in this case). The evidence rules out alternative paths that omit `expand_account`, as the task success depends on materializing source account codes via this operation. The trajectory shows that even with `store_expanded` and `period_expanded` completed, the worksheet did not meet the deliverable.

**Unresolved Cases:**  
- Whether `expand_account` could have been deferred or combined with other operations (e.g., after `load_dictionary` or `index_accounts`) is untested in this trajectory.  
- The possibility that `account_expanded` might have been implicitly generated by another operation (e.g., via `map_lines` or `aggregate`) remains unproven, as the available outputs list does not confirm this.  

**Citation:**  
Trajectory **R18** demonstrates that omitting `expand_account` leads to a failed publication, even with other expansions completed. The required output `account_expanded` was never produced, confirming its necessity.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment Precedence

**Supported Rule:**  
To satisfy a work order requiring `dictionary_attached`, the `load_dictionary` tool must be applied **before** attempting publication. This is evidenced by the failed publication in trajectory **R19**, where the required output `dictionary_attached` was never generated despite successful expansion of the account group (`account_expanded`).

**Applicability:**  
- **Required Output Dependency:** The task success condition explicitly demands `dictionary_attached` as the deliverable.  
- **Observation:** In R19, the `publish` action failed because the worksheet lacked `dictionary_attached`, even though other outputs like `account_expanded` and `source_rows` were present.  
- **Unresolved Case:** The trajectory does not test whether `load_dictionary` would succeed if applied, as the order was terminated after the failed publication.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Ruled Out:** Publishing without `dictionary_attached` is invalid (per R19's terminal failure).  
- **Untested:** Whether `load_dictionary` would resolve the task if applied before `publish` (e.g., by attaching the dictionary).  

**Alternative Explanations Preserved:**  
- The supplier's batch might already include the dictionary, but this is not indicated in the starting_stock or available_outputs.  
- The `load_dictionary` tool might require prerequisites (e.g., `account_index`) not present in R19, but this is unverified.  

**Actionable Insight:**  
For tasks requiring `dictionary_attached`, prioritize `load_dictionary` after account expansion (`expand_account`) and before `publish`. Reuse existing outputs like `account_expanded` to avoid redundant steps.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Work Order `ledger-r09-training-20`

**Supported Rule:**  
When `source_rows` becomes available (via `expand_account`), **immediately publish** without further processing. The trajectory confirms that `source_rows` was present after **step 3** (expand_account), but publication was delayed until **step 6** (after unnecessary `map_lines` and `aggregate`). The failed publication (`publication_rejected`) suggests the system required `source_rows` to be finalized and published **before** additional steps that overwrite or modify it.

**Applicability:**  
- **Required Output:** The deliverable explicitly demands `source_rows` with period, store, source account, and signed amount.  
- **Critical Timing:** Publishing must occur **after** `source_rows` is fully populated but **before** downstream operations like `map_lines` or `aggregate`, which may alter or depend on it.  

**Evidence from Trajectory R20:**  
- **Step 3** (`expand_account`) produced `source_rows`, but the user proceeded to `map_lines` and `aggregate`, leading to a failed publication.  
- **Observation:** The system rejected the final publication, indicating `source_rows` was not in the correct state at that point (likely overwritten by later steps).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:**  
  - `map_lines` and `aggregate` are **not required** for the deliverable (`source_rows` alone suffices).  
  - Expanding `period` or `store` is **not necessary** when `store_expanded` is already in `starting_stock`.  
- **Untested:**  
  - Whether `source_rows` requires validation (e.g., via `inspect`) before publication.  
  - If `dictionary_attached` (from `load_dictionary`) is a prerequisite for `source_rows` (though the trajectory implies it is not).  

**Alternative Explanations:**  
- The failed publication might stem from a missing prerequisite (e.g., `dictionary_attached` not being used in `source_rows`), but the trajectory does not confirm this.  
- The system might require `source_rows` to be the **only** output present at publication, which was violated by later steps.  

**Actionable Insight:**  
Prioritize publishing **immediately after** `source_rows` is available (via `expand_account`) to avoid overwriting it with downstream operations. Reordering steps to publish earlier would have likely succeeded.
</trajectory_skill>