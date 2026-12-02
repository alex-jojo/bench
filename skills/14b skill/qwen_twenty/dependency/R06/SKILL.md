<trajectory_skill id="R01">


### Provisional Skill: Account Expansion for Required Output

**Supported Rule**:  
If the required output is `account_expanded` (as in this task), **expanding the account group** using the `expand_account` tool is a valid and necessary step to materialize the original source account codes. This action directly produces the required output and enables successful publication.

**Applicability**:  
- **Observations**: In trajectory R01, `expand_account` was applied when `account_expanded` was missing, and it succeeded. The subsequent `publish` was accepted, confirming the output met the deliverable.  
- **Resource Context**: The task required no prior processing steps (starting_stock only included `base_worksheet`), so `expand_account` was the first needed operation.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Other paths (e.g., using `index_accounts` or `load_dictionary` first) were not explored here but might be relevant in tasks requiring account indexing or dictionary attachment.  
- **Ruled Out**: No evidence suggests that `expand_account` is unnecessary or invalid in this context. The trajectory confirms it works for the stated goal.  

**Reservations**:  
A single example cannot establish that `expand_account` is *always* required for `account_expanded` (e.g., if prerequisites like `dictionary_attached` were missing, it might fail). However, this case confirms it is a valid approach when the worksheet lacks `account_expanded` and no prior processing conflicts exist.  

**Cited Evidence**:  
- Trajectory R01: `expand_account` produced `account_expanded`, enabling publication.  
- Terminal outcome: `task_success` with `correct_submission` after `expand_account` and `publish`.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Period Expansion for Key Materialization

**Supported Rule:**  
To materialize the period key on records (required output `period_expanded`), the `expand_period` tool must be applied to open the exposed period group. This was confirmed in trajectory **R02**, where `expand_period` (step 3) directly produced the required output, enabling successful publication.

**Applicability:**  
This rule applies when the deliverable explicitly requires `period_expanded` and the worksheet lacks it initially (as in R02's `initially_missing_outputs`). The operation is irreversible and consumes 1 work unit.

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_store` or `expand_account` indirectly enable period key materialization through dependencies? (Not ruled out here, as R02 also used `expand_account` but it was not critical for the required output.)  
- **Evidence-Ruled-Out:** Tools like `aggregate` or `map_lines` do not produce `period_expanded` and would not fulfill the deliverable directly (per tool descriptions).  

**Alternative Explanations Preserved:**  
If the worksheet already contains `period_expanded` via supplier inputs, no action is needed. However, in this case, the initial state lacked it, requiring explicit expansion.  

**Trajectory Reference:**  
- R02: `expand_period` (step 3) generated `period_expanded`, which was validated by the `publish` step (step 4).
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Store Expansion for Store Key Materialization

**Supported Rule**:  
When the required deliverable is `store_expanded` (e.g., "Hand off the worksheet with the store key materialized on its records"), expanding the store group directly via `expand_store` satisfies the target output. This is confirmed by trajectory **R03**, where `expand_store` produced `store_expanded` in Step 3, enabling successful publication in Step 4.

**Applicability**:  
This rule applies when the target output is explicitly `store_expanded` and no prior processing (e.g., mapping or aggregation) is required. The trajectory shows that expanding the store group directly fulfilled the deliverable without intermediate steps.

**Unresolved Cases**:  
- **Untested Possibility**: Could `store_expanded` require prior operations like `map_lines` or `aggregate` in other scenarios? (Not ruled out here, as the trajectory did not test this.)  
- **Evidence-Ruled-Out Case**: No need to call `expand_account` or `expand_period` when the deliverable is strictly `store_expanded` (as seen in R03, where these expansions were performed but not required for the final output).  

**Note**: A single trajectory cannot establish universal rules. This skill is provisional and context-dependent. Alternative workflows (e.g., involving `map_lines` or `aggregate`) remain plausible in untested scenarios.  

**Cited Trajectory**: R03 (Steps 1–4).
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Account Index Handoff Optimization

**Supported Rule:**  
When the target deliverable is the `account_index` (linking source accounts to supplier keys), the `index_accounts` tool is both necessary and sufficient to complete the task, provided the `dictionary_attached` prerequisite is already satisfied. This is confirmed by trajectory **R04**, where `index_accounts` was executed once and immediately enabled successful publication.

**Applicability:**  
- **Prerequisite Check:** The starting stock must include `dictionary_attached` (as in R04). If absent, `load_dictionary` would be required first.  
- **Output Validation:** The presence of `account_index` in available outputs (post-`index_accounts`) directly triggers publication success, as observed in step 4 of R04.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Tools like `expand_account`, `map_lines`, or `aggregate` are unnecessary here. Their absence in R04’s successful path, combined with the explicit requirement for `account_index`, confirms they do not contribute to this specific deliverable.  
- **Untested:** Whether alternative workflows (e.g., `load_dictionary` + `index_accounts`) could also succeed if `dictionary_attached` were missing. This remains unresolved due to lack of evidence.  

**Limitations:**  
A single trajectory cannot confirm that `index_accounts` is *always* sufficient. Other scenarios (e.g., missing prerequisites, conflicting operations) may require additional steps.  

**Cited Evidence:**  
- Trajectory **R04** (steps 2–4): `index_accounts` → `account_index` → `publish` (accepted).  
- Terminal outcome: `task_success = true`, `correct_submission = true`.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill:  
**To deliver `mapped_rows` for reporting-line detail, first index accounts (`index_accounts`), then expand the store group (`expand_store`) to expose source rows, and finally map lines (`map_lines`).**  

#### Observations:  
- The trajectory **R05** successfully achieved `mapped_rows` by executing `index_accounts` → `expand_store` → `map_lines` → `publish` in 4 calls, meeting the required output with optimal efficiency.  
- **Evidence rules out** the need for `expand_account` or `expand_period` in this case, as their outputs (`account_expanded`, `period_expanded`) were already present in the initial worksheet.  
- **Untested possibilities** include alternative sequences (e.g., reordering expansions) or using `aggregate` if grouping totals were required, but these were unnecessary here.  

#### Applicability:  
This sequence applies when:  
1. `source_rows` are nested in a store group requiring expansion.  
2. `account_index` is needed to link postings to supplier records.  
3. The target output is `mapped_rows` (reporting-line assignment).  

#### Unresolved Cases:  
- Whether `expand_account` or `expand_period` is required if their outputs were missing initially (not tested here).  
- Whether `aggregate` could be used earlier if store-level totals were also needed (not applicable in this task).  

**Note:** This skill is provisional; alternative paths may exist depending on initial worksheet state.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting-line Assignment Workflow

**Supported Rules:**  
- **Sequence Requirement:** To deliver original postings with reporting lines (`mapped_rows`), the steps `load_dictionary` → `index_accounts` → `map_lines` → `publish` are necessary and sufficient when starting from a base worksheet with pre-expanded groups (`account_expanded`, `period_expanded`, `store_expanded`) and `source_rows`.  
- **Resource Sufficiency:** Success depends on having ≥4 work units (as in trajectory R06, which used 3 units for processing and 1 for publication).  

**Applicability:**  
- This sequence applies when the worksheet already contains `source_rows` and expanded groups (as per `starting_stock` in R06).  
- `load_dictionary` and `index_accounts` are prerequisites for `map_lines`, which directly produces the required `mapped_rows`.  

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative paths (e.g., reordering expansions or using `inspect` mid-flow) are untested here.  
- **Evidence-Ruled-Out Cases:** Operations like `aggregate` or expanding groups (`expand_account`, etc.) are unnecessary here because the required output (`mapped_rows`) does not depend on them (trajectory R06 succeeded without them).  

**Caveat:** A single trajectory cannot confirm this is the *only* valid path. Other configurations (e.g., missing `source_rows` or different resource counts) might require adjustments.  

**Trajectory Reference:** R06 (terminal task_success with 4/4 steps correct).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Index Accounts → Map Lines → Aggregate → Publish**

**Supported Rules**  
1. **Dependency Order**:  
   - `index_accounts` must precede `map_lines` (as `map_lines` requires `account_index`).  
   - `map_lines` must precede `aggregate` (as `aggregate` requires `mapped_rows`).  
   - `aggregate` produces `store_totals`, the required deliverable for publication.  

2. **Efficiency**:  
   - Completing these three processing steps (indexing, mapping, aggregation) in sequence with no redundant calls achieves the target deliverable in **4 steps**, matching the minimum required (`minimum_total_calls`: 4).  

**Applicability**  
- This sequence applies when the worksheet lacks `account_index`, `mapped_rows`, and `store_totals` but has `source_rows` and `dictionary_attached` (as in trajectory R07).  
- Reuse of pre-existing expansions (`account_expanded`, `period_expanded`, `store_expanded`) avoids unnecessary calls.  

**Unresolved Cases**  
- **Untested Possibilities**: Could alternative orders (e.g., `expand_store` before `map_lines`) also work if prerequisites are met? Not ruled out by this trajectory.  
- **Evidence-Ruled-Out Cases**: Applying `aggregate` before `map_lines` would fail due to missing `mapped_rows` (trajectory R07’s steps confirm this dependency).  

**Caveats**  
- A single trajectory cannot confirm this is the *only* valid sequence. Other paths may exist if prerequisites are satisfied differently.  
- Publication requires `store_totals` but does not depend on `expand_*` operations, which may be optional in some contexts.  

**Observations from R07**  
- `index_accounts` → `map_lines` → `aggregate` → `publish` successfully generated `store_totals` and met the deliverable.  
- No work units were exhausted, and all steps had non-zero process scores.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expand Store Group to Generate Source Rows

**Supported Rule**:  
Expanding the store group (`expand_store`) is necessary to produce the required `source_rows` output for the deliverable. This was observed in trajectory **R08**, where `source_rows` appeared in `available_outputs` after `expand_store` was executed (step 3). Publishing succeeded immediately afterward (step 4), confirming that `source_rows` met the work order’s target.

**Applicability**:  
- **Required for Deliverable**: The trajectory establishes that `expand_store` is a critical prerequisite for generating `source_rows`, which is explicitly named as the deliverable.  
- **Order of Operations**: Expanding `account` and `period` groups (steps 1–2) did not produce `source_rows`, but they may be part of a broader worksheet setup. However, the evidence does not confirm their necessity for the deliverable itself.  

**Untested Possibilities**:  
- Whether `expand_account` or `expand_period` could be omitted if the worksheet structure allows skipping them (e.g., if `source_rows` are already accessible without full group expansion).  
- Alternative paths to `source_rows` (e.g., via `map_lines` or `aggregate`) are not ruled out, though they were not tested in this trajectory.  

**Unresolved Cases**:  
- The role of `account_index` and `dictionary_attached` in enabling `source_rows` remains unexplored. Their presence in `starting_stock` suggests they may be prerequisites for expansions but were not directly tested here.  

**Caveat**:  
A single trajectory cannot establish universal rules. For example, `source_rows` might depend on other factors (e.g., `map_lines` or `index_accounts`) in different configurations. Always verify prerequisites and worksheet state before applying expansions.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment Workflow

**Established Rule:**  
To attach the account dictionary (`dictionary_attached`), first ensure `source_rows` are available by expanding the store (`expand_store`). This step was necessary in trajectory **R09** because `source_rows` were not present in the initial `starting_stock` and could only be obtained via `expand_store`.

**Applicability:**  
This applies when `source_rows` are missing from the worksheet and the task requires `dictionary_attached`. The evidence shows that `expand_store` was required to unlock `source_rows` in this case, enabling subsequent dictionary attachment.

**Unresolved Cases:**  
- **Untested Possibility:** Could `source_rows` be obtained via other expansions (e.g., `expand_account` or `expand_period`)? The trajectory does not test this.  
- **Alternative Paths:** If `source_rows` were already present in `starting_stock`, `expand_store` might be skipped. However, this case does not confirm that scenario.  

**Observations from R09:**  
- `expand_store` → unlocked `source_rows` (required for `load_dictionary`).  
- `load_dictionary` → directly produced `dictionary_attached` (the required output).  
- Publication succeeded only after `dictionary_attached` was present.  

**Evidence Rules Out:**  
- Attempting `load_dictionary` before `source_rows` are available (as in this case, `source_rows` were missing initially and had to be generated first).  

**Note:** A single trajectory cannot confirm universal dependencies, but this workflow is supported by the observed steps here.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Map Lines After Expanding Period/Store and Indexing Accounts**

**Supported Rule**:  
To achieve the required `mapped_rows` output, the sequence **expand_period → expand_store → index_accounts → map_lines → publish** is effective. This ensures prerequisites like `source_rows` (from `expand_store`) and `account_index` (from `index_accounts`) are available before mapping. The trajectory **R10** confirms this path completes the deliverable in 5 optimal calls.

**Applicability**:  
- **Required Output**: `mapped_rows` (target of the work order).  
- **Prerequisites**:  
  - `source_rows` (generated by `expand_store`).  
  - `account_index` (generated by `index_accounts`).  
  - `dictionary_attached` (already in `starting_stock`).  
- **Order Dependency**: Expanding groups (`expand_period`, `expand_store`) must precede indexing and mapping.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` (instead of `expand_period`) be omitted? The initial `starting_stock` includes `account_expanded`, so this step may not be necessary. However, the trajectory does not test this alternative.  
- **Evidence-Ruled-Out**:  
  - Aggregation (`aggregate`) is unnecessary here, as the deliverable is `mapped_rows`, not `store_totals`.  
  - `load_dictionary` is redundant, as `dictionary_attached` is already in `starting_stock`.  

**Alternative Explanations**:  
- The order of `expand_period` and `expand_store` may be interchangeable if both are required to unlock `source_rows` and period-specific data.  
- `inspect` was not used in this trajectory, but it could verify resource availability before critical steps.  

**Cited Trajectory**:  
- **R10**: Successfully applied the sequence, achieving `mapped_rows` and publication with no voided operations.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Prerequisite Mapping for Period Expansion

**Supported Rule:**  
To expand the period (`expand_period`), the worksheet must first produce `mapped_rows` via `map_lines`. The trajectory shows that attempting `expand_period` without prior mapping caused a voided candidate, confirming that `mapped_rows` is a prerequisite for `expand_period`.

**Applicability:**  
- **Required Output:** `period_expanded` (target of the work order).  
- **Dependency Chain:**  
  `map_lines` (produces `mapped_rows`) → `expand_period` (produces `period_expanded`).  
- **Observations:**  
  - In trajectory R11, `expand_period` failed after `load_dictionary` and `index_accounts`, which do not generate `mapped_rows`.  
  - The terminal state explicitly notes the work order was "scrapped" due to the voided candidate.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_period` succeed if `map_lines` is executed first? (Not confirmed here.)  
- **Alternative Explanations:** The failure might also depend on other missing prerequisites (e.g., `source_rows`), but the evidence directly links the void to the absence of `mapped_rows`.  

**Actionable Insight:**  
Prioritize `map_lines` before `expand_period` to satisfy dependencies. Reordering steps to include mapping first may resolve the void.  

**Cited Trajectory:**  
- R11: `expand_period` failed after missing `mapped_rows`, leading to work order termination.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Prerequisite for Indexing Accounts

**Observations from Trajectory R12**  
- Attempting `index_accounts` without first attaching the account dictionary via `load_dictionary` caused the work order to fail (candidate voided).  
- The required output `account_index` was never produced, despite `account_expanded` and `source_rows` being available.  

**Established Rule**  
- **`index_accounts` requires `dictionary_attached` as a prerequisite.**  
  - The failure in step 4 confirms that the operation cannot proceed without the dictionary being loaded.  

**Untested Possibility**  
- Whether `index_accounts` also requires `account_expanded` or `source_rows` as prerequisites (not ruled out by this trajectory).  

**Alternative Explanations**  
- The failure might stem from missing `source_rows` or incomplete expansion of account groups, but the trajectory shows `source_rows` were available after `expand_store`.  

**Applicability**  
- Always perform `load_dictionary` before `index_accounts` to avoid voiding the candidate.  
- This rule is specific to this instance; other trajectories may have different dependencies.  

**Unresolved Cases**  
- Whether other operations (e.g., `map_lines`, `aggregate`) depend on `dictionary_attached` remains untested.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Prerequisite Validation for Expansion Operations

**Observations:**  
In trajectory R13, attempting `expand_store` immediately after `expand_account` caused a permanent void (terminal `work_order_ended`: true). The available outputs at step 4 only included `account_expanded`, `base_worksheet`, and `dictionary_attached`, with missing prerequisites like `mapped_rows` and `account_index`. This suggests that `expand_store` requires unmet dependencies (e.g., mapped data or indexed accounts) to succeed.

**Supported Rules:**  
- **Prerequisite Dependency:** Expansion operations (e.g., `expand_store`) likely require prior processing steps (e.g., `map_lines` or `index_accounts`) to generate necessary intermediate outputs.  
- **Single-Use Constraint:** Applying an operation with unmet prerequisites voids the candidate, as seen when `expand_store` failed due to missing `mapped_rows` or `account_index`.

**Unresolved Cases:**  
- The exact prerequisites for `expand_store` are not explicitly documented in the tool descriptions. Alternative explanations include:  
  - **Untested Possibility:** `expand_store` might require `period_expanded` first (though this is speculative).  
  - **Evidence-Ruled-Out Possibility:** `expand_store` cannot succeed without `mapped_rows` (implied by the void after step 4).  

**Applicability:**  
This skill applies to tasks requiring `store_expanded` as a deliverable. Prioritize completing `map_lines` and `index_accounts` before attempting `expand_store`. Inspection (`inspect`) is recommended to confirm prerequisite outputs are available.  

**Cited Trajectory:**  
- R13: `expand_store` failed with `candidate_void` after `expand_account`, indicating missing dependencies.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Dictionary Attachment Precondition

**Observations:**  
In trajectory R14, attempting `load_dictionary` after `expand_account` caused irreversible voiding of the candidate. The starting_stock already included `dictionary_attached`, indicating the dictionary was preloaded. The system rejected the redundant `load_dictionary` call, confirming that **reapplying an operation when its output is already present in starting_stock voids the candidate**.

**Established Rules:**  
- **Invalid Operation:** Applying `load_dictionary` when `dictionary_attached` is already in starting_stock is invalid and voids the candidate.  
- **Prerequisite Check:** Operations like `load_dictionary` must be skipped if their output is already present to avoid voiding the candidate.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Redundant `load_dictionary` calls are invalid when `dictionary_attached` is preloaded.  
- **Untested:** Whether other operations (e.g., `expand_period`, `map_lines`) could resolve the missing `source_rows` requirement without triggering voids.  

**Alternative Explanations Preserved:**  
The failure may also stem from incomplete processing steps (e.g., missing `map_lines` to generate `mapped_rows`), but the immediate void was caused by the redundant `load_dictionary` call. Further testing is needed to confirm if alternative paths (e.g., skipping `load_dictionary`) could achieve the deliverable.  

**Applicability:**  
This rule applies to any operation whose output is already present in starting_stock. Always verify availability before invoking such tools.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Prerequisite Expansion for Mapping**

**Observations from Trajectory R15**:
- Attempting `map_lines` without `source_rows` in available outputs caused irreversible failure (candidate voided). 
- `source_rows` are not present in the initial `starting_stock` or available outputs until explicitly expanded via `expand_store`.

**Supported Rule**:
- **`map_lines` requires `source_rows` as a prerequisite**. These rows are only accessible after expanding the store group (`expand_store`), which produces `store_expanded` and exposes `source_rows`.

**Applicability**:
- If `source_rows` are missing, `map_lines` cannot be applied. This aligns with the system's rule that operations with missing prerequisites void the candidate.

**Untested Possibility**:
- Whether `expand_store` could be bypassed if `source_rows` were already present in the base worksheet (not confirmed here).

**Unresolved Cases**:
- No evidence confirms whether `expand_store` is required to unlock `source_rows` or if alternative expansions (e.g., `expand_account`) could achieve the same. 

**Cited Trajectory**:
- R15: `map_lines` failed due to missing `source_rows`, which were never generated in the observed steps.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Account Index Prerequisite for Mapping**

**Supported Rule:**  
The `map_lines` operation requires the `account_index` output (produced by `index_accounts`) to be completed before it can be applied. In trajectory **R16**, attempting `map_lines` without first invoking `index_accounts` caused irreversible failure (`candidate_void`). This establishes that `index_accounts` is a prerequisite for `map_lines`.

**Applicability:**  
- **Required Order:** `index_accounts` must precede `map_lines` to avoid voiding the candidate.  
- **Observed Dependencies:** `expand_store` (to generate `source_rows`) and `load_dictionary` (to attach the account dictionary) were correctly executed in R16 but failed to resolve the dependency on `account_index`.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Applying `map_lines` without `account_index` is invalid (evidenced by R16's failure).  
- **Untested:** Whether other prerequisites (e.g., `expand_account`) are also required for `map_lines`—this trajectory does not confirm or refute this.  

**Alternative Explanations Preserved:**  
- The failure in R16 might also involve missing `store_expanded` or `period_expanded` groupings, but these were present in the starting stock.  
- The necessity of `dictionary_attached` for `map_lines` is implied but not definitively proven here.  

**Trajectory Evidence:**  
- **R16 Steps 2–3:** `expand_store` and `load_dictionary` succeeded but did not enable `map_lines` due to missing `account_index`.  
- **R16 Step 4:** `map_lines` triggered `candidate_void`, confirming the dependency on `index_accounts`.  

**Actionable Insight:**  
Always invoke `index_accounts` before `map_lines` to ensure the account index is available for mapping operations.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Mapping Precedence Over Aggregation

**Supported Rule**:  
To achieve the required output `mapped_rows`, **`map_lines` must be applied to `source_rows`** after completing `index_accounts`. This step is necessary because `map_lines` directly assigns reporting lines to postings, fulfilling the deliverable. 

**Applicability**:  
- **Prerequisite Check**: `index_accounts` (to link accounts) must be completed before `map_lines` (to assign lines).  
- **Observation**: In trajectory **R17**, `index_accounts` was successfully executed, but the subsequent attempt to use `aggregate` failed. This failure confirms that `aggregate` (which produces `store_totals`) requires prerequisites not yet met (e.g., `mapped_rows` or completed expansions).  

**Untested Possibility**:  
Whether `aggregate` could be used *after* `map_lines` to generate `store_totals` as an auxiliary output remains untested in this case.  

**Evidence-Ruled-Out Case**:  
Using `aggregate` before `map_lines` is invalid here, as it caused a `candidate_void`. This aligns with the rule that processing steps must follow dependency chains (e.g., `source_rows` → `map_lines` → `mapped_rows` before aggregation).  

**Unresolved Cases**:  
- Whether `expand_*` operations (e.g., `expand_store`) are required before `map_lines` is not clarified by this trajectory.  
- The role of `dictionary_attached` in enabling `map_lines` is not confirmed.  

**Cited Trajectory**:  
- **R17**: Attempted `aggregate` after `index_accounts` but before `map_lines`, leading to void. `mapped_rows` was never produced.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Expand Store Group to Materialize Store Key**

#### Supported Rules:
- **Observation**: The required output `store_expanded` is not generated by expanding account or period groups alone. In trajectory R18, expanding `account` and `period` (steps 2–3) did not fulfill the deliverable, as `store_expanded` remained missing when publication was attempted (step 4).
- **Applicability**: To satisfy a work order requiring `store_expanded`, the `expand_store` tool must be applied. This is inferred from the tool's description ("Open an exposed store group") and the fact that `store_expanded` is explicitly listed as a required output in the work order.

#### Untested Possibility:
- Whether `expand_store` would succeed if called **before** `expand_account` or `expand_period` (current order: account → period → publish). The trajectory does not test this reorder.

#### Evidence-Ruled-Out Cases:
- **Expanding account/period alone is insufficient** for `store_expanded`. The failed publication in R18 confirms this, as `store_expanded` was never produced despite expanding other groups.

#### Alternative Explanations:
- The worksheet might require additional prerequisites (e.g., a dictionary or index) for `expand_store`, but these were already present in the starting stock (`dictionary_attached`, `account_index`). No evidence suggests this is the case here.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Store Expansion for Source Access

**Supported Rule**:  
Expanding the store group (`expand_store`) is necessary to expose `source_rows` when the worksheet initially lacks them. This action is valid when the store group is exposed and unexpanded, as observed in trajectory R19 (step 2). The operation successfully added `source_rows` and `store_expanded` to available outputs, indicating this is a reliable prerequisite for downstream processing.

**Applicability**:  
This rule applies when the worksheet is missing `source_rows` and the store group is exposed but unexpanded. The expansion is single-use and irreversible, so it must be performed before any operations dependent on `source_rows` (e.g., `map_lines`, `index_accounts`).

**Unresolved Cases**:  
- **Untested Possibility**: Whether `source_rows` are required for the `index_accounts` operation (trajectory R19 did not attempt this step).  
- **Evidence-Ruled-Out**: The trajectory confirms that publication fails without the required output `account_index`, which was never generated. This rules out publication as a valid terminal action until the index is built, regardless of `source_rows` availability.

**Alternative Explanations**:  
The failure in R19 might have been due to missing prerequisites for `index_accounts` (e.g., unattached dictionary via `load_dictionary` or incomplete mapping). These dependencies were not tested, so their necessity remains unresolved.  

**Observations**:  
- Trajectory R19 (step 2): `expand_store` successfully produced `source_rows`.  
- Trajectory R19 (step 4): `publish` failed because `account_index` was missing, despite `source_rows` being present.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Preserve Source Rows for Deliverables Requiring Them**

**Observations:**  
- In trajectory R20, `source_rows` became available after the `expand_store` step (step 3).  
- However, the subsequent `map_lines` step (step 4) replaced `source_rows` with `mapped_rows`, making the required deliverable (`source_rows`) unavailable.  
- The failed publication (step 6) occurred despite `source_rows` being present earlier, indicating that processing steps modifying `source_rows` invalidated the deliverable.  

**Supported Rules:**  
1. **Publication Dependency:** If the deliverable explicitly requires `source_rows`, avoid operations that replace them (e.g., `map_lines`) until after publication.  
2. **Timing of Publication:** Publish immediately after `source_rows` becomes available (e.g., after `expand_store`) if no further processing is required.  

**Untested Possibility:**  
- Publishing at step 3 (when `source_rows` were available) might have succeeded, as the deliverable was met.  

**Evidence-Ruled-Out Cases:**  
- Using `map_lines` or `aggregate` before confirming deliverable completeness risks invalidating `source_rows` and causing publication failure.  

**Alternative Explanations:**  
- The deliverable might implicitly require `mapped_rows` or `store_totals`, but the trajectory’s terminal outcome confirms the deliverable explicitly required `source_rows`.  

**Actionable Insight:**  
Always verify the deliverable’s required outputs against the `available_outputs` list before applying irreversible processing steps.
</trajectory_skill>