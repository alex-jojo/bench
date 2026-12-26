<trajectory_skill id="R01">


### Provisional Skill: Expand Store Group for Store Key Materialization

**Supported Rule**:  
If the required output is `store_expanded` (e.g., for materializing the store key), **expanding the store group** (`expand_store`) is sufficient to fulfill the deliverable, assuming the base worksheet is already present and no additional prerequisites are required. This is evidenced by trajectory **R01**, where `expand_store` directly produced `store_expanded`, enabling successful publication.

**Applicability**:  
- **Observed Conditions**: The base worksheet was present, and no other outputs (e.g., `account_index`, `mapped_rows`) were needed.  
- **Action**: `expand_store` was applied once, costing 1 work unit and 1 call.  
- **Outcome**: The required `store_expanded` output was achieved, and publication succeeded.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: No need to expand account/period groups or perform mapping/indexing if the deliverable only requires `store_expanded`.  
- **Untested**: Whether `expand_store` alone suffices in cases where the base worksheet lacks nested store groups or requires prior dictionary attachment (`load_dictionary`).  

**Reservations**:  
A single trajectory cannot confirm that `expand_store` is universally sufficient. Alternative explanations (e.g., hidden dependencies on `dictionary_attached` or `source_rows`) remain plausible in other contexts. Always verify initial worksheet state and required outputs before skipping steps.  

**Cited Evidence**:  
- Trajectory **R01** steps 2–4: `expand_store` → `store_expanded` → `publish` succeeded.  
- Terminal outcome: `new_required_outputs_completed` = 1 (matching `store_expanded`).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Account Expansion for Source Code Materialization

**Supported Rule:**  
To fulfill a work order requiring `account_expanded` (materializing original source account codes), apply the `expand_account` tool **after** ensuring the `dictionary_attached` prerequisite is met. This action directly produces the required output and enables successful publication.

**Applicability:**  
- **Required Output:** `account_expanded` is explicitly needed for the deliverable.  
- **Prerequisite:** `dictionary_attached` must be present (included in `starting_stock`).  
- **Efficiency:** Avoid unnecessary expansions (e.g., `expand_store`) unless other dependencies mandate them. In this case, `expand_store` was not required for the target deliverable.

**Unresolved Cases:**  
- Whether `expand_store` or other expansions are required in workflows with overlapping deliverables (e.g., if `store_totals` were needed).  
- If `dictionary_attached` is missing, `expand_account` would fail, but this case assumes it is already supplied.

**Evidence from Trajectory R02:**  
- `expand_account` (Step 3) produced `account_expanded`, satisfying the required output.  
- `expand_store` (Step 2) was unnecessary for this deliverable but did not block publication.  
- Publication succeeded after `account_expanded` was available, confirming it as the critical step.  

**Alternative Explanations:**  
- The `expand_store` step might have been a redundant action, but the system accepted the workflow regardless.  
- Other orders with different deliverables (e.g., `store_totals`) might require `expand_store` or `aggregate`.  

**Conclusion:**  
Prioritize `expand_account` when `account_expanded` is the target. Avoid unproven expansions to minimize calls.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Period Expansion for Key Materialization

**Supported Rule**:  
When the required output is `period_expanded` (targeting period key materialization), the critical action is to invoke `expand_period` **after** ensuring prerequisite expansions (e.g., `expand_store` and `expand_account`) are completed. This sequence satisfies the worksheet's structural dependencies for publication.

**Applicability**:  
- **Observations**: In trajectory R03, `expand_store` (step 1) and `expand_account` (step 2) were prerequisites for `expand_period` (step 3), which generated the required `period_expanded` output. Publication succeeded immediately after this step.  
- **Resource Constraints**: The order used 4 calls (minimum possible) and 4 work units, aligning with the efficiency metric (`qualified_call_efficiency: 1.0`).  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: No evidence suggests that skipping `expand_store` or `expand_account` would suffice for `period_expanded`. The worksheet’s initial state (with `starting_stock=["base_worksheet"]`) likely required these expansions to unlock the period group.  
- **Untested**: Whether alternative paths (e.g., reordering expansions or using `inspect` to validate prerequisites) could achieve the same result with equivalent efficiency.  

**Alternative Explanations Preserved**:  
- The necessity of `expand_store` and `expand_account` might depend on the base worksheet’s structure (not explicitly described here).  
- The `period_expanded` output could theoretically be generated without prior expansions if the worksheet’s initial state already met dependencies, but this case does not test that scenario.  

**Cited Evidence**:  
- Trajectory R03 steps 1–4 confirm the sequence `expand_store` → `expand_account` → `expand_period` → `publish` as valid.  
- Terminal outcome: `task_success: true`, `correct_submission: true`, and `necessary_output_process_score: 1.0` validate the rule’s correctness for this instance.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Index Accounts for Account Index Delivery

**Supported Rule**:  
When the required output is `account_index` and the starting stock includes `dictionary_attached`, the `index_accounts` tool is sufficient to complete the work order. This is evidenced by trajectory **R04**, where `index_accounts` was applied directly after inspection, producing the required `account_index` and enabling successful publication.

**Applicability**:  
This rule applies to work orders targeting the delivery of an account index, provided the workbook already includes the supplier's dictionary (`dictionary_attached`). No prior expansions (e.g., `expand_account`, `expand_store`) or mappings (`map_lines`) were required in this case.

**Unresolved Cases**:  
- **Untested Possibilities**: Whether `index_accounts` depends on unmentioned prerequisites (e.g., pre-processing of `source_rows` or `account_expanded`). The trajectory did not test scenarios where `dictionary_attached` was missing or where additional expansions were required.  
- **Ruled Out by Evidence**: The need for `map_lines` or `aggregate` in this specific case is ruled out, as their outputs (`mapped_rows`, `store_totals`) were not required for the deliverable.  

**Caveat**:  
A single example cannot establish an "always" rule. While `index_accounts` succeeded here, other configurations (e.g., missing `dictionary_attached`, nested group expansions) may require additional steps. Alternative explanations (e.g., `index_accounts` relying on implicit data in `base_worksheet`) remain plausible but untested.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: *Index Accounts, Expand Period, Map Lines, Publish*

**Supported Rule**:  
To deliver `mapped_rows` (reporting-line detail), first generate an `account_index` via `index_accounts`, then open `source_rows` via `expand_period`, and apply `map_lines` to assign reporting lines. Publish once `mapped_rows` is available.  

**Applicability**:  
This sequence succeeded in trajectory **R05** where:  
- `index_accounts` provided the account index (prerequisite for mapping).  
- `expand_period` unlocked `source_rows` (original postings).  
- `map_lines` directly produced the required `mapped_rows`.  
- Publication was valid after fulfilling the deliverable.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` or `expand_store` also unlock prerequisites? Not ruled out here.  
- **Evidence-Ruled-Out**: No need for `aggregate` or `load_dictionary` in this case, as `store_totals` and `dictionary_attached` were already in starting_stock.  

**Alternative Explanations**:  
Other tool orders (e.g., reordering `expand_period` and `index_accounts`) might work if dependencies are met, but this trajectory confirms the efficacy of the above sequence.  

**Cited Evidence**: Trajectory R05 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Load Dictionary, Index Accounts, Map Lines, Publish**

#### Supported Rules:
1. **Prerequisite Order**: When the required output is `mapped_rows`, first attach the account dictionary (`load_dictionary`), then build the account index (`index_accounts`), followed by mapping lines (`map_lines`). This sequence ensures dependencies (e.g., `account_index` for `map_lines`) are satisfied before final publication.
2. **Publication Trigger**: Publish immediately after generating `mapped_rows` if the worksheet meets the deliverable, as confirmed by `terminal.task_success` in this case (trajectory R06).

#### Applicability:
- **Observed Conditions**: Starting stock includes `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`). No expansions were needed, as they were already present.
- **Resource Constraints**: Sufficient work units (7 initially) to complete the sequence without exhaustion.

#### Unresolved Cases:
- **Alternative Paths**: If `account_expanded` or other groups were missing from starting stock, expansions (`expand_account`, `expand_period`, etc.) might be required first. This case does not test such scenarios.
- **Dictionary Dependency**: Assumes `load_dictionary` is always required for `index_accounts`. If the dictionary were pre-attached, this step could be skipped.

#### Evidence:
- Trajectory R06 successfully completed with 4 calls: `load_dictionary` → `index_accounts` → `map_lines` → `publish`.
- Observations confirm `mapped_rows` were generated and accepted via publication, with no irreversibly failed steps.

#### Untested Possibilities:
- Whether `load_dictionary` can be skipped if the dictionary is already attached (e.g., in starting stock).
- Whether `map_lines` could be reordered with other operations if dependencies change.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Store Close Schedule Processing

**Supported Rules**  
- **Sequence Dependency**: To deliver `store_totals`, the steps `index_accounts` → `map_lines` → `aggregate` must be executed in order. This sequence ensures prerequisites (e.g., `mapped_rows` for aggregation) are met.  
- **Resource Efficiency**: If `account_expanded`, `period_expanded`, and `store_expanded` are already present (as in trajectory R07), expansions are unnecessary.  
- **Publication Trigger**: Submit via `publish` only after `store_totals` is generated and all required outputs are complete.  

**Applicability**  
- **Ruled Out**: Aggregation without prior `map_lines` (trajectory R07 confirms `mapped_rows` is a prerequisite for `aggregate`).  
- **Untested Possibilities**:  
  - Whether `load_dictionary` or `inspect` are required if initial expansions are missing.  
  - Alternative orders of expansions (e.g., `expand_store` before `index_accounts`).  

**Unresolved Cases**  
- Trajectory R07 assumes pre-existing expansions. If expansions are missing, whether `expand_store`/`expand_account` must be performed first is untested.  
- No evidence confirms whether `dictionary_attached` is strictly required for `index_accounts` or if it can be skipped.  

**Cited Evidence**  
- Trajectory R07 (steps 1–4): Confirms `index_accounts` → `map_lines` → `aggregate` → `publish` as a valid sequence.  
- Observations: `mapped_rows` and `account_index` are prerequisites for `aggregate` and `store_totals`.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expand Store, Account, and Period Groups to Generate Source Rows

**Observations from Trajectory R08:**  
- Expanding `store`, `account`, and `period` groups (via `expand_store`, `expand_account`, `expand_period`) sequentially enabled the availability of `source_rows` in the worksheet.  
- Publication succeeded only after these expansions, confirming that `source_rows` were a required output for the deliverable.  
- No prior expansions or processing steps were present in the starting stock, so these three operations were necessary to meet the task requirements.  

**Supported Rules:**  
1. **Expansions as Prerequisites:** To generate `source_rows`, the agent must expand the `store`, `account`, and `period` groups. This sequence (or equivalent reordering) was sufficient in this case.  
2. **Publication Dependency:** The `publish` step succeeded only after `source_rows` were available, confirming that the deliverable required these rows.  

**Applicability:**  
- This rule applies when the target deliverable explicitly requires `source_rows` and the starting stock lacks them.  
- The order of expansions may be flexible (as legal operations are reorderable), but all three are likely required.  

**Unresolved Cases:**  
- **Untested Possibilities:** Could fewer expansions suffice if some data was already implied by the starting stock? (Not ruled out here.)  
- **Alternative Explanations:** Might `source_rows` be generated by a different sequence (e.g., expanding only `store` and `period` first)? (Unverified in this trajectory.)  

**Evidence-Ruled-Out Cases:**  
- Applying `publish` before expanding any groups would fail, as `source_rows` were not present initially.  
- Reusing outputs like `account_index` or `dictionary_attached` alone does not generate `source_rows`.  

**Note:** This skill is provisional and derived from one trajectory. Further testing is needed to confirm if all three expansions are universally required or if subsets suffice in other contexts.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule:**  
Attaching the account dictionary via `load_dictionary` is sufficient to fulfill a work order targeting `dictionary_attached` when no other prerequisites are required. Observations from trajectory **R09** confirm that executing `load_dictionary` directly produces the required output and enables successful publication.

**Applicability:**  
This rule applies when the worksheet already contains necessary expansions (e.g., `account_expanded`, `store_expanded`) and the target deliverable is solely `dictionary_attached`. The trajectory shows that intermediate steps like `expand_period` or `inspect` are not strictly required for this specific task, though they may be part of broader workflows.

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative methods (e.g., reusing existing outputs, skipping expansions) might also achieve `dictionary_attached` but were not tested here.  
- **Evidence-Ruled-Out Cases:** Steps like `map_lines` or `aggregate` are unnecessary for this task, as their outputs (`mapped_rows`, `store_totals`) were not required for publication in this instance.  

**Preserved Alternatives:**  
The trajectory does not confirm whether `load_dictionary` is universally required for all `dictionary_attached` tasks. Other scenarios might involve prerequisites (e.g., `index_accounts`) or dependencies on unmapped data.  

**Cited Trajectory:**  
- **R09** demonstrates that `load_dictionary` alone suffices for the target `dictionary_attached`, with no irreversibly failed steps or conflicting operations.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Work Order `ledger-r03-training-10`

**Supported Rule:**  
To deliver *reporting-line detail* (i.e., `mapped_rows`), **expand_account** and **index_accounts** must be completed before **map_lines**, and **expand_period** must be completed to expose `source_rows` as a prerequisite for mapping.  

**Applicability:**  
- **expand_account** and **index_accounts** establish account linkage (via `account_index`) required for mapping.  
- **expand_period** unlocks `source_rows`, which is mandatory for **map_lines** to operate.  
- **map_lines** directly produces the required `mapped_rows` output.  
- **publish** is valid only after `mapped_rows` is available.  

**Observations from Trajectory R10:**  
- `account_expanded` and `account_index` were prerequisites for mapping.  
- `source_rows` became available only after **expand_period** was applied.  
- **map_lines** succeeded only after all dependencies were met.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether **load_dictionary** or **expand_store** could be omitted in other configurations (not required here).  
- **Ruled Out:** Use of **aggregate** or **publish** before `mapped_rows` was generated (would void the candidate).  

**Unresolved Cases:**  
- No evidence confirms whether **index_accounts** depends on **load_dictionary** (dictionary attachment was present but unused).  
- No evidence confirms if **expand_account** and **expand_period** could be reordered without failure.  

**Trajectory Evidence:**  
- Steps 1–5 (R10) confirm the sequence: `expand_account` → `index_accounts` → `expand_period` → `map_lines` → `publish`.  
- Terminal success validates that this sequence meets the deliverable with minimal calls.  

**Alternative Explanations Preserved:**  
- Other paths (e.g., using **aggregate** first) might fail due to missing prerequisites.  
- The role of `dictionary_attached` in this case remains unproven (not used in the successful path).
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Account Group Exposure Requirement

**Supported Rule**:  
The `expand_account` tool requires the account group to be *exposed* before it can be applied. In this case, attempting `expand_account` without ensuring the account group was exposed caused the operation to void the candidate, ending the order.

**Applicability**:  
- **Observations**: The trajectory shows that after loading the dictionary (`dictionary_attached`) and indexing accounts (`account_index`), the agent attempted `expand_account` but triggered a `candidate_void`. This implies the account group was not exposed at that time, making the operation invalid.  
- **Prerequisite Dependency**: The `expand_account` tool's description states it "opens an exposed account group," but the failure here suggests the group was not exposed, even after prior steps.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: The account group was not exposed at the time of the `expand_account` call. This is confirmed by the irreversible failure and voided candidate.  
- **Untested**: Whether other operations (e.g., `expand_store` or `expand_period`) could indirectly expose the account group, or if a missing prerequisite (e.g., incomplete dictionary mapping) prevented exposure.  

**Unresolved Cases**:  
- A single example cannot confirm that *all* failures of `expand_account` are due to unexposed groups. Alternative explanations (e.g., missing permissions, worksheet corruption) remain possible.  
- The trajectory does not clarify whether the account group was ever exposed during the task.  

**Cited Trajectory**:  
- **ID**: R11  
- **Key Observation**: `expand_account` caused `candidate_void` despite prior completion of `load_dictionary` and `index_accounts`, indicating exposure was not confirmed.  

**Actionable Insight**:  
Before applying `expand_account`, verify that the account group is exposed (e.g., via inspection or prior expansion steps). This avoids voiding the candidate and ensures compliance with the tool's prerequisites.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Account Index Prerequisite

**Observations:**  
In trajectory R12, attempting `index_accounts` immediately voided the candidate after expanding `account` and `period` groups but **without** first attaching the account dictionary via `load_dictionary`. This suggests the `index_accounts` tool requires the dictionary to be attached before processing.

**Supported Rule:**  
To execute `index_accounts` successfully, the `load_dictionary` tool must be applied first to attach the account dictionary to the workbook. This is inferred from the failure to produce `account_index` when `load_dictionary` was omitted.

**Applicability:**  
This rule applies when the target output is `account_index` and the worksheet lacks the `dictionary_attached` state. The failure in R12 confirms that missing this prerequisite voids the candidate.

**Unresolved Cases:**  
- Whether `expand_account` alone (without `load_dictionary`) could suffice for `index_accounts` (untested in this case).  
- If other tools (e.g., `map_lines`) might indirectly satisfy this dependency (not observed here).  

**Cited Evidence:**  
- Trajectory R12: `index_accounts` failed after `expand_account` and `expand_period`, but `load_dictionary` was never called.  
- The `load_dictionary` tool explicitly produces `dictionary_attached`, which is not listed in the initial `starting_stock` or `available_outputs` at the time of failure.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Order-Dependent Expansion for Period Key Materialization

**Supported Rule**:  
Expanding the period group (`expand_period`) requires prerequisite operations to be completed first. In this case, attempting `expand_period` immediately after `expand_store` failed, indicating that period expansion depends on prior steps like account indexing or mapping.

**Applicability**:  
- **Established by Observations**:  
  - Trajectory `R13` shows that calling `expand_period` before other critical steps (e.g., `index_accounts`, `map_lines`) results in irreversible failure (`candidate_void`).  
  - The system's feedback (`process_score: 0.25`, `task_success: false`) confirms that incomplete prerequisites invalidate the operation.  

- **Untested Possibilities**:  
  - Whether `expand_period` could succeed if preceded by `index_accounts` or `map_lines` (not tested here).  
  - Whether `load_dictionary` (already in `starting_stock`) influences period expansion dependencies.  

**Unresolved Cases**:  
- The exact sequence of prerequisites for `expand_period` is not explicitly documented in the tool descriptions.  
- Alternative explanations (e.g., `expand_period` requiring `store_expanded` as a prerequisite) remain untested.  

**Actionable Insight**:  
Prioritize completing account-indexing or mapping operations before attempting period expansion to avoid voiding the candidate. This aligns with the system's emphasis on reusing supplied outputs and avoiding redundant processing.  

**Cited Trajectory**:  
- `R13`: Failed `expand_period` attempt after `expand_store`, with `process_score: 0.25` and `task_success: false`.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Expansion Order and Dictionary Timing

**Supported Rules:**
- **Expansion Prerequisite:** Expanding store, account, and period groups (`expand_store`, `expand_account`, `expand_period`) must occur before attempting to map lines (`map_lines`) or load the dictionary (`load_dictionary`). This ensures structural readiness for subsequent processing steps.
- **Dictionary Attachment Check:** The `load_dictionary` tool should only be invoked if `dictionary_attached` is not already present in `available_outputs`, as redundant attachment voids the candidate.

**Applicability:**
- Observed in trajectory **R14**: Attempting `load_dictionary` after `expand_store` (but before `map_lines`) triggered a void because `dictionary_attached` was already present. The required output `source_rows` was never generated due to missing `map_lines` execution.

**Unresolved Cases:**
- **Untested Possibility:** Could `map_lines` succeed without prior `expand_account` or `expand_period`? (Not tested in R14; evidence only rules out premature `load_dictionary`.)
- **Alternative Explanation:** The failure in R14 might also stem from insufficient work units to complete all required steps (only 7 units allocated, with 4 calls used).

**Key Observations:**
- `load_dictionary` fails if `dictionary_attached` is already present (R14 step 4).
- `source_rows` requires `map_lines`, which depends on expanded groups (`store_expanded`, `account_expanded`, `period_expanded`). These were not all completed in R14.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Store Close Schedule Processing

**Supported Rule:**  
To deliver `store_totals`, **expand_store** or **expand_account** must first generate `source_rows`, which are prerequisites for **map_lines**. Subsequent **aggregate** produces the required `store_totals`.

**Applicability:**  
- **Observed Conditions (R15):**  
  - `source_rows` were missing when **map_lines** was called, causing a void.  
  - `account_expanded` and `store_expanded` were in starting_stock but did not implicitly provide `source_rows`.  
  - **index_accounts** (producing `account_index`) was applied before resolving `source_rows`, which was unnecessary for this failure.  

- **Untested Possibility:**  
  - Expanding `store_expanded` (via **expand_store**) might unlock `source_rows` for mapping.  

- **Evidence-Ruled-Out Possibility:**  
  - Directly calling **map_lines** without `source_rows` is invalid (confirmed by R15's void).  
  - **index_accounts** alone does not resolve missing `source_rows`.  

**Unresolved Cases:**  
- Whether `source_rows` are generated by **expand_store** or **expand_account** requires testing.  
- The role of `dictionary_attached` in mapping is unclear but not directly linked to this failure.  

**Action Plan for Future Tasks:**  
1. Inspect available outputs to confirm presence of `source_rows`.  
2. If absent, apply **expand_store** or **expand_account** to unlock them.  
3. Use **map_lines** to generate `mapped_rows`, then **aggregate** for `store_totals`.  
4. Avoid redundant steps like **index_accounts** unless `account_index` is explicitly required.  

**Cited Trajectory:** R15 (failed due to missing `source_rows` during **map_lines**).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Account Index Prerequisite for Mapping**

**Supported Rule**:  
The `map_lines` operation requires the `account_index` to be completed before it can succeed. This is evidenced by the voided candidate in step 4 of trajectory R16, where `map_lines` was attempted without first invoking `index_accounts`. The observation shows `account_index` was missing from available outputs at the time of mapping, leading to irreversible failure.

**Applicability**:  
This rule applies when `map_lines` is used to assign reporting lines to postings. The `account_index` (produced by `index_accounts`) is a prerequisite for mapping, as it links source accounts to supplier records. Without this index, the mapping operation cannot resolve account identifiers, causing the candidate to be voided.

**Unresolved Cases**:  
- Whether `load_dictionary` (which attaches the account dictionary) is also required before `map_lines` remains untested in this trajectory. While the dictionary was attached in step 3, the failure occurred in step 4, suggesting the index, not the dictionary, was the missing prerequisite.  
- Alternative explanations (e.g., missing `source_rows` or insufficient work units) are ruled out by the observation: `source_rows` were available after `expand_period` (step 2), and work units were sufficient (5 remaining at step 4).

**Trajectory Evidence**:  
- **R16**: `map_lines` failed after `load_dictionary` but before `index_accounts`, confirming the index is required.  
- **Observation**: `account_index` was not among available outputs at step 4, while `dictionary_attached` was present.  

**Actionable Insight**:  
Always invoke `index_accounts` before `map_lines` to ensure the account index is available for resolving postings. This avoids voiding the candidate and aligns with the dependency chain:  
`expand_period` → `index_accounts` → `map_lines` → `aggregate` (for `store_totals`).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Index Accounts Before Mapping

**Supported Rule**:  
To deliver `mapped_rows` (reporting-line assignments), first perform `index_accounts` to establish the account index linking source accounts to supplier records. This is a prerequisite for mapping operations.  

**Applicability**:  
- Observed in trajectory **R17**: `index_accounts` was successfully executed (step 2), producing `account_index` and enabling further processing.  
- The failed attempt to run `aggregate` (step 4) likely failed due to missing prerequisites (e.g., `mapped_rows` or `store_totals` were not yet available).  

**Untested Possibility**:  
Whether `map_lines` (to generate `mapped_rows`) is required after `index_accounts` remains untested in this trajectory. The evidence does not confirm if `map_lines` is necessary or if `publish` could be used directly after `index_accounts`.  

**Evidence-Ruled-Out Case**:  
Using `aggregate` before `mapped_rows` is invalid. The trajectory shows that attempting `aggregate` without the required grouping data (e.g., `mapped_rows` or `store_expanded`) caused a permanent void, ending the order.  

**Unresolved Case**:  
Whether `map_lines` is the minimal required step after `index_accounts` to fulfill the deliverable is unresolved. Alternative paths (e.g., publishing directly after `index_accounts`) are not confirmed by this data.  

**Cited Trajectory**:  
- R17: `index_accounts` succeeded (step 2), but `aggregate` failed (step 4).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Expand Period Group for Period Key Materialization**

**Supported Rules & Observations**  
- **Observation**: In trajectory R18, the required output `period_expanded` was missing despite completing `expand_store` and `expand_account`. The failed publication suggests that the period group was not expanded, which is necessary to materialize the period key on records.  
- **Applicability**: The `expand_period` tool must be used to achieve `period_expanded`, as this is the only operation that directly produces it (per tool descriptions). The evidence rules out completing the task without expanding the period group.  

**Untested Possibilities**  
- Alternative paths (e.g., reordering expansions or combining with other tools like `map_lines`) might still work but were not tested here.  

**Unresolved Cases**  
- No evidence confirms whether `expand_period` alone suffices or if additional steps (e.g., `map_lines`, `aggregate`) are required before publication.  

**Cited Trajectory**  
- R18: `expand_store` and `expand_account` did not fulfill the `period_expanded` requirement, leading to publication rejection.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill:  
**When the deliverable requires an `account_index`, ensure `source_rows` are available and perform `map_lines` before attempting to publish.**  

#### Observations:  
- In trajectory **R19**, the `account_index` (target output) was missing when the agent attempted to publish, causing rejection.  
- The `source_rows` became available after expanding the period (`expand_period`), but **no `map_lines`** was executed to process them.  
- The `index_accounts` tool (which produces `account_index`) likely requires `mapped_rows` as input, which would only be generated by `map_lines`.  

#### Applicability:  
- This rule applies when the deliverable explicitly requires `account_index` and `source_rows` are exposed via expansion.  
- **Untested possibility**: Could `index_accounts` be triggered directly without `map_lines`?  
- **Evidence rules out**: Publishing without `account_index` is invalid, as shown in R19.  

#### Unresolved Cases:  
- Whether `index_accounts` depends on `map_lines` or if `source_rows` can be indexed directly.  
- Whether other expansions (e.g., `expand_account`) are required for `index_accounts`.  

**Alternative explanation**: The failure in R19 might also stem from missing `dictionary_attached` (needed for indexing), but this is not confirmed by the trajectory.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Unlocking Source Rows via Period Expansion

**Supported Rules & Observations:**
- **Expanding the period group (`expand_period`)** is necessary to make `source_rows` available on the worksheet. This was observed in trajectory **R20**, where `source_rows` appeared in `available_outputs` after step 3 (post-`expand_period`). 
- **Publication fails if `source_rows` is not the sole deliverable**. Despite `source_rows` being present after step 3, the agent proceeded with additional steps (`map_lines`, `aggregate`) and published after `store_totals` was generated. The terminal outcome (`task_success: false`) suggests that the deliverable may require **only** `source_rows` (not further processing like mapping or aggregation), and the extra steps may have unnecessarily consumed work units and calls.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Ruled out**: `source_rows` is not accessible without first expanding the period group. The trajectory confirms this dependency.
- **Untested**: Whether other expansions (e.g., `expand_store` or `expand_account`) are required for the deliverable. The trajectory did not test this, as `store_expanded` was already in `starting_stock` and `expand_account` was performed but not linked to the deliverable’s success.

**Unresolved Cases:**
- The failure to publish in R20 despite `source_rows` being present suggests **additional conditions** (e.g., formatting, completeness of `source_rows`, or other hidden prerequisites) may be required for publication. This example does not confirm whether `source_rows` alone suffices or if further steps (e.g., `map_lines`) are mandatory for the deliverable. Alternative explanations include:
  - The `source_rows` in `available_outputs` may not meet the deliverable’s quality criteria (e.g., missing fields like signed amounts).
  - The publication tool may require specific outputs (e.g., `mapped_rows`) alongside `source_rows`, even if not explicitly stated in the task.

**Applicability:**
- This rule applies to work orders where the deliverable explicitly requests `source_rows` and the worksheet requires period expansion to unlock them. It does not generalize to cases where the deliverable requires derived outputs (e.g., `mapped_rows` or `store_totals`).
</trajectory_skill>