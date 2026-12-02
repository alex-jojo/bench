<trajectory_skill id="R01">


### Provisional Skill: Account Expansion for Materialization

**Supported Rule:**  
When the required deliverable is `account_expanded` (e.g., "hand off the worksheet with original source account codes materialized"), the `expand_account` tool suffices to fulfill the target. This was confirmed in trajectory **R01**, where `expand_account` produced the required output and enabled successful publication.

**Applicability:**  
- **Prerequisite:** The worksheet must contain the supplier's batch (as per `starting_stock`).  
- **Observation:** The `account_expanded` output was absent initially but became available after applying `expand_account`.  
- **Efficiency:** This step required **1 call** and **1 work unit**, meeting the "fewest calls" objective.  

**Unresolved Cases:**  
- **Untested Possibility:** Could other operations (e.g., `load_dictionary` or `index_accounts`) also enable `account_expanded`?  
- **Evidence-Ruled-Out Possibility:** Aggregation (`aggregate`) or mapping (`map_lines`) were unnecessary here, as the deliverable did not require grouped totals or reporting lines.  

**Alternative Explanations:**  
- The success might depend on the absence of conflicting expansions (e.g., `expand_period` or `expand_store`) in this case.  
- If the `base_worksheet` lacked nested account groups, `expand_account` would fail, but this was not tested here.  

**Caveat:**  
This rule applies only to cases where `account_expanded` is the sole required output. Trajectory **R01** does not confirm whether `expand_account` is universally sufficient for all "materialization" tasks.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Store Expansion for Required Output

**Supported Rule:**  
To achieve the required output `store_expanded` (as in trajectory R02), the `expand_store` operation must be performed. This is evidenced by the successful publication after `expand_store` completed, with `store_expanded` appearing in the available outputs.

**Applicability:**  
This rule applies when the deliverable explicitly requires `store_expanded` and no prior processing steps (e.g., `expand_account`, `map_lines`) are mandated by the task. The trajectory confirms that `expand_store` alone suffices for this target.

**Unresolved Cases:**  
- **Untested Possibility:** Whether `expand_account` or other expansions are prerequisites for `expand_store` in other configurations. The trajectory included `expand_account` but did not rule out its necessity for unrelated tasks.  
- **Alternative Explanation:** The `expand_account` step in R02 might have been redundant for this specific deliverable, but its inclusion does not contradict the success of `expand_store`. Further evidence would be needed to confirm if it was unnecessary here or part of a broader workflow.

**Observations from R02:**  
- `expand_store` directly produced `store_expanded`, which met the deliverable.  
- The evidence rules out the need for `map_lines` or `aggregate` in this case, as they were not used.  
- The task succeeded with 4 calls (including inspection), but the minimum required was 3, suggesting potential optimization.  

**Note:** A single trajectory cannot establish universal rules (e.g., "always use `expand_store`"), but this case supports its use for `store_expanded` when no conflicts arise.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Period Expansion for Key Materialization

**Supported Rule:**  
To materialize the period key on the worksheet (i.e., produce `period_expanded`), the `expand_period` tool must be applied. Observations from trajectory **R03** confirm that after expanding the period group, the required output `period_expanded` became available, enabling successful publication.

**Applicability:**  
This rule applies when the deliverable explicitly requires `period_expanded` as the target output. The trajectory shows that `expand_period` is sufficient to achieve this, though other expansions (e.g., `expand_account`, `expand_store`) were also performed in this instance.

**Unresolved Cases:**  
- **Untested Possibility:** Whether `expand_period` alone is sufficient without prior expansions (e.g., `expand_account`, `expand_store`). The evidence here does not confirm or rule out the necessity of these steps, as they may be optional or context-dependent.  
- **Evidence-Ruled-Out Case:** No evidence suggests that `expand_period` fails if applied directly (without prior expansions). The trajectory’s success after all three expansions does not invalidate the possibility of a shorter path.

**Alternative Explanations:**  
The prior expansions (`expand_account`, `expand_store`) might have been performed to satisfy unrelated prerequisites or to unlock nested groups. However, the trajectory’s outcome does not confirm their necessity for the period key materialization. Further testing is required to validate minimal steps.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Index Accounts for Batch Index Delivery

**Supported Rule**:  
When the required output is `account_index` and the worksheet already contains `base_worksheet` and `dictionary_attached` (as in starting_stock), directly apply `index_accounts` to produce the batch index. This satisfies the deliverable with minimal calls, avoiding unnecessary expansions or mappings.

**Applicability**:  
- **Observed Conditions**:  
  - Target: Deliver `account_index` (trajectory R04).  
  - Starting_stock includes `base_worksheet` and `dictionary_attached`.  
  - No prior expansions or mappings are needed for this output.  

- **Evidence**:  
  - Applying `index_accounts` immediately generates `account_index` (step 2, reward +1).  
  - Inspection confirms the output is available (step 3).  
  - Publication succeeds without further processing (step 4, task success).  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**:  
  - Expansions (`expand_account`, `expand_store`) or mappings (`map_lines`) are unnecessary here, as they do not contribute to `account_index`. The trajectory shows these steps are skipped without failure.  
  - Aggregation (`aggregate`) is irrelevant for this deliverable.  

- **Untested**:  
  - Whether `index_accounts` depends on other hidden prerequisites (e.g., unmentioned data transformations). The trajectory assumes `base_worksheet` and `dictionary_attached` are sufficient.  

**Alternative Explanations**:  
- If `dictionary_attached` were missing, `load_dictionary` would be required first.  
- If `index_accounts` failed, expansions might be needed to resolve data structure issues (not tested here).  

**Trajectory Reference**:  
- R04: `index_accounts` → `inspect` → `publish` achieves task success with 4 calls (optimal minimum is 2, but efficiency is 0.5 due to inspection steps).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Index Accounts, Expand Period, Map Lines, Publish**

**Supported Rules and Observations**  
- **Index accounts** (`index_accounts`) is required before mapping lines, as it produces the `account_index` needed for assigning reporting lines.  
- **Expanding the period** (`expand_period`) unlocks access to `source_rows`, a prerequisite for `map_lines` to assign reporting lines to original postings.  
- **Mapping lines** (`map_lines`) directly generates the required output `mapped_rows`, fulfilling the work order's target.  
- **Publish** completes the order once `mapped_rows` is available, confirmed by the terminal `task_success` status.  

**Applicability**  
This sequence applies when the required output is `mapped_rows`, starting_stock includes `account_expanded` and `dictionary_attached`, and `source_rows` is initially missing. The trajectory (ID: **R05**) confirms that expanding the period (not account or store) is necessary to access `source_rows` for mapping.  

**Unresolved Cases**  
- Whether alternative expansions (e.g., `expand_account` or `expand_store`) could also unlock `source_rows` is untested.  
- The necessity of `index_accounts` before `map_lines` is supported here but not universally proven (single-example limitation).  

**Evidence**  
- `index_accounts` → `account_index` (Step 1).  
- `expand_period` → `source_rows` (Step 2).  
- `map_lines` → `mapped_rows` (Step 3).  
- `publish` succeeds after `mapped_rows` is available (Step 4).  

**Excluded Possibilities**  
- Reordering steps (e.g., mapping before indexing or expanding) would fail due to missing prerequisites, as evidenced by the irreversible failure rule in the interface.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Map Lines After Dictionary and Indexing**

**Supported Rule**:  
When the target is to deliver original postings with reporting lines assigned (i.e., `mapped_rows` required), **load the dictionary**, **index accounts**, and **map lines** in sequence, then **publish**. This sequence ensures prerequisites (e.g., `account_index` for `map_lines`) are met and avoids voiding candidates.  

**Applicability**:  
- Starting stock includes `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  
- No prior processing of `map_lines` or `account_index` exists in the worksheet.  

**Observations from R06**:  
- `load_dictionary` (step 1) attaches the account dictionary, enabling `index_accounts` (step 2) to link source accounts to supplier keys.  
- `map_lines` (step 3) uses the `account_index` to assign reporting lines to `source_rows`, producing `mapped_rows` (required output).  
- `publish` (step 4) succeeds because all prerequisites are met, and the worksheet meets the deliverable.  

**Untested Possibilities**:  
- Could `expand_account` or `expand_store` be skipped if their data is already in `source_rows`?  
- Might `index_accounts` be redundant if the supplier’s batch already includes account mappings?  

**Evidence-Ruled-Out Cases**:  
- Skipping `load_dictionary` or `index_accounts` would leave `map_lines` without necessary account mappings, voiding the candidate (as seen in failed episodes where prerequisites were missing).  
- Reordering steps (e.g., `map_lines` before `index_accounts`) would fail due to missing dependencies.  

**Alternative Explanations**:  
- If `account_index` is preloaded in the base worksheet, `load_dictionary` might be unnecessary. However, R06’s success depends on explicitly attaching the dictionary first.  

**Trajectory ID**: R06 (terminal task success, optimal call efficiency).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Index-Accounts-Then-Map-Then-Aggregate for Store Totals**

#### **Supported Rules**  
1. **Prerequisite Chain for `store_totals`:**  
   - To deliver `store_totals`, **`index_accounts`** (to generate `account_index`) must precede **`map_lines`** (to generate `mapped_rows`), which must precede **`aggregate`** (to generate `store_totals`).  
   - *Observation from trajectory R07:* These three steps were executed in sequence, producing the required outputs in order.  

2. **Precondition Check for Processing Tools:**  
   - **`index_accounts`** requires `dictionary_attached` (already in `starting_stock` in this case).  
   - **`map_lines`** requires `source_rows` (also in `starting_stock`).  
   - *Observation from trajectory R07:* No explicit expansion steps (`expand_account`, `expand_period`, etc.) were needed because the required groups were already in `starting_stock`.  

3. **Publication Triggers:**  
   - **`publish`** succeeds only when `store_totals` is present and all required outputs are completed.  
   - *Observation from trajectory R07:* `publish` was called after `aggregate` completed `store_totals`, and the task succeeded.  

---

#### **Applicability**  
- **When** the deliverable is `store_totals` and `starting_stock` includes `source_rows`, `dictionary_attached`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  
- **Avoid** redundant steps: If `account_index`, `mapped_rows`, or `store_totals` are already present, skip their respective tools.  

---

#### **Unresolved Cases**  
- **Untested Possibility:** Could `expand_account`/`expand_period`/`expand_store` be required if their outputs are missing from `starting_stock`?  
  - *Evidence:* Not ruled out here (trajectory R07 assumed these were already expanded).  
- **Untested Possibility:** Could `map_lines` or `aggregate` be reordered if prerequisites are met?  
  - *Evidence:* Ruled out by the failure penalty for applying operations with missing prerequisites.  

---

#### **Alternative Explanations**  
- If `dictionary_attached` or `source_rows` are missing, `index_accounts` or `map_lines` would fail, requiring prior expansion or loading steps.  
- The `aggregate` step might require specific grouping keys (not specified here), which could vary by task.  

--- 

**Cited Trajectory:** R07 (steps 1–4).  
**Key Output Chain:** `index_accounts` → `map_lines` → `aggregate` → `publish`.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Period Expansion for Source Rows

**Supported Rule:**  
Expanding the period group (`expand_period`) is required to generate `source_rows`, which is the deliverable's core output. This was confirmed in trajectory **R08**, where `source_rows` became available *after* `expand_period` was applied (step 3), enabling successful publication (step 4).

**Applicability:**  
- **Necessary Prerequisite:** The trajectory establishes that `expand_period` must be executed to unlock `source_rows`. Without this step, the deliverable cannot be completed.  
- **Order Independence:** Other expansions (`expand_account`, `expand_store`) were performed in this case but are not strictly required for the deliverable. Their inclusion may depend on worksheet configuration or unrelated prerequisites.  

**Unresolved Cases:**  
- **Alternative Paths:** The evidence does not rule out scenarios where `source_rows` might be available without expanding the period group (e.g., if preloaded by the supplier). This single example cannot confirm or refute such possibilities.  
- **Optional Steps:** Whether `expand_account` and `expand_store` are mandatory or merely preparatory steps remains untested here.  

**Cited Trajectory:**  
- **R08:** `expand_period` (step 3) unlocked `source_rows`, enabling publication. Other expansions were applied but not strictly validated as necessary for this deliverable.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule**:  
When the target is to "Hand off the worksheet with the correct account dictionary attached," the `load_dictionary` tool must be applied to produce the `dictionary_attached` output. This is confirmed by trajectory **R09**, where `load_dictionary` was successfully used (step 3) and the resulting `dictionary_attached` output enabled publication (step 4).

**Applicability**:  
This rule applies when the required output is explicitly `dictionary_attached` and the worksheet lacks this output initially (as in R09's `initially_missing_outputs`). The tool is single-use and does not require prior expansions or mappings.

**Unresolved Cases**:  
- **Untested Possibility**: Could `load_dictionary` be skipped if the dictionary was already attached via the supplier's batch? (Not ruled out here, as the supplier's batch might not include it.)  
- **Evidence-Ruled-Out**: Steps like `expand_period` (step 2 in R09) or `inspect` (step 1 in R09) are unnecessary for achieving `dictionary_attached` alone. The trajectory shows these steps did not contribute to the required output.

**Alternative Explanations**:  
The suboptimal call efficiency (4 calls vs. minimum 2) suggests redundant steps (e.g., expanding groups) might be avoidable. However, the core dependency—`load_dictionary` → `dictionary_attached` → `publish`—is validated.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Map Lines After Expanding Store, Indexing Accounts, and Expanding Period**

**Established Rules**  
- When the deliverable requires `mapped_rows` (reporting-line detail), the sequence **expand_store → index_accounts → expand_period → map_lines → publish** is sufficient if `account_expanded` and `dictionary_attached` are pre-supplied.  
- **Observations from R10**:  
  - `expand_store` and `expand_period` unlocked `source_rows` (prerequisite for `map_lines`).  
  - `index_accounts` produced `account_index`, which likely links accounts to supplier records for mapping.  
  - `map_lines` directly generated the required `mapped_rows` output.  

**Untested Possibilities**  
- **Alternative pathways**: Could `expand_account` replace `expand_store`/`expand_period` if account/period groups were initially closed?  
- **Redundant steps**: Is `index_accounts` necessary if `dictionary_attached` already maps accounts? (R10 assumes it is.)  

**Evidence-Ruled-Out Cases**  
- **Aggregate or load_dictionary**: Unneeded here, as `store_totals` and dictionary attachment were not required for the deliverable.  
- **Reordering expansions**: Attempting `map_lines` before `expand_period` would fail due to missing `source_rows` (observed in R10’s step 3).  

**Unresolved Cases**  
- Whether `expand_store`/`expand_period` can be skipped if `source_rows` are already visible in `starting_stock`.  
- If `account_index` can be derived from `dictionary_attached` without explicit `index_accounts` processing.  

**Applicability**  
This skill applies to work orders targeting `mapped_rows` with pre-supplied `account_expanded` and `dictionary_attached`. Adjustments may be needed if prerequisites differ.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Store Expansion Prerequisites

**Observations Establish:**  
In trajectory R11, attempting `expand_store` immediately after `index_accounts` and `load_dictionary` caused a permanent candidate void. This suggests that **`expand_store` requires unmet prerequisites** (e.g., mapped rows, aggregated data, or exposed groups) that were not present in the worksheet at that stage. The failure occurred despite completing dictionary attachment and account indexing, indicating these steps alone are insufficient.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Expanding the store group (`expand_store`) without prior mapping or aggregation is invalid in this context. The void confirms that the operation cannot proceed without unresolved dependencies (e.g., missing `mapped_rows` or `store_totals`).  
- **Untested:** Whether alternative prerequisites (e.g., `map_lines` first, or `aggregate` with specific keys) could enable `expand_store` successfully. The trajectory does not test these possibilities.

**Applicability & Limitations:**  
This rule applies to this instance but cannot be generalized as an "always" rule. A single failure does not prove universal dependencies. For example, if `expand_store` were attempted after `map_lines` or `aggregate`, it might succeed. Future tasks should test whether mapping or aggregation resolves the void.  

**Unresolved Cases:**  
- Whether `expand_store` depends on `mapped_rows` or `store_totals` explicitly.  
- If other expansions (e.g., `expand_account`, `expand_period`) have different prerequisite requirements.  

**Trajectory Reference:**  
- **R11 Step 4:** `expand_store` triggered a void after `load_dictionary` and `index_accounts`, with available outputs: `base_worksheet`, `dictionary_attached`, `account_index`. No `mapped_rows` or `source_rows` were present.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Precedence for Indexing

**Supported Rule:**  
To successfully execute `index_accounts` (which produces the required `account_index`), the `load_dictionary` operation must be completed first. This is inferred from the failure in trajectory **R12**, where `index_accounts` was voided after being called without prior attachment of the account dictionary (`dictionary_attached`). The observation establishes that the absence of `dictionary_attached` (a prerequisite for mapping account codes to supplier keys) invalidated the operation.

**Applicability:**  
This rule applies when the target deliverable requires `account_index` and the worksheet lacks `dictionary_attached`. The trajectory confirms that skipping `load_dictionary` leads to irreversible failure in indexing.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Using `index_accounts` without first attaching the dictionary (as in R12) is invalid.  
- **Untested:** Whether alternative prerequisites (e.g., `mapped_rows` or `account_expanded`) could substitute for `dictionary_attached` in this context.  

**Unresolved Cases:**  
- No evidence confirms if `load_dictionary` alone is sufficient for `index_accounts` success (e.g., whether other prerequisites like `account_expanded` or `source_rows` are also required).  
- The trajectory does not test whether reordering expansions (e.g., `expand_account` before `load_dictionary`) would affect outcomes.  

**Cited Trajectory:**  
- **R12**: `index_accounts` failed after `expand_store`, `expand_period`, but before `load_dictionary`, voiding the candidate.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: **Period Expansion Dependency Check**

**Observations from Trajectory R13**  
- Attempting `expand_period` immediately after `expand_account` resulted in a **candidate_void** (terminal failure).  
- The required output `period_expanded` was not achieved, and the order was scrapped.  
- At the time of the failed `expand_period` call, available outputs included `account_expanded`, `base_worksheet`, and `dictionary_attached` (no `mapped_rows` or `account_index`).  

**Established Rules**  
- **Untested possibility**: `expand_period` might succeed if prerequisites like `map_lines` or `index_accounts` are completed first.  
- **Evidence rules out**: Directly expanding the period group without addressing account-indexing or mapping dependencies in this configuration.  

**Alternative Explanations**  
- The failure could stem from missing prerequisites (e.g., unprocessed `source_rows` or incomplete account indexing).  
- The order of operations (e.g., expanding accounts before periods) might not align with hidden dependencies.  

**Applicability**  
This skill applies to work orders requiring `period_expanded` when account-level processing (e.g., `index_accounts`, `map_lines`) is incomplete. Reordering steps or verifying prerequisites may resolve the issue.  

**Unresolved Cases**  
- Whether `expand_period` could succeed with alternative tool sequences (e.g., `map_lines` → `index_accounts` → `expand_period`).  
- If `dictionary_attached` alone suffices for period expansion or if additional data linkage is required.  

**Cited Trajectory**: R13 (Step 4: `expand_period` voided due to missing prerequisites).
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Avoid Redundant Dictionary Attachment

**Supported Rule**:  
If the `dictionary_attached` output is already present in the starting_stock (as indicated in the work order), the `load_dictionary` tool must not be applied. Attempting to reattach an already-supplied dictionary voids the candidate and ends the order, as observed in step 4 of trajectory R14.

**Applicability**:  
This rule applies to any task where the starting_stock explicitly includes `dictionary_attached`. Reusing existing outputs is mandatory to avoid irreversible failure.

**Unresolved Cases**:  
- Whether `dictionary_attached` is required for downstream operations (e.g., `index_accounts` or `map_lines`) remains untested in this trajectory.  
- The necessity of inspecting available outputs before applying tools (e.g., step 3 in R14) is supported but not explicitly validated as a universal best practice here.

**Observations from R14**:  
- `load_dictionary` failed because `dictionary_attached` was already in starting_stock.  
- The episode ended prematurely due to this redundancy, despite earlier successful steps (e.g., `expand_account`).  

**Alternative Explanations**:  
- The `load_dictionary` step might have been intended to update or verify the dictionary, but the tool's semantics do not allow reattachment.  
- The failure does not rule out other sequences (e.g., `expand_store` → `map_lines` → `publish`) but highlights the criticality of checking prerequisites.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Prerequisite Validation for Mapping Operations

**Observations from Trajectory R15**  
- The `map_lines` operation failed irreversibly when executed without `source_rows` in the available outputs.  
- `source_rows` were explicitly listed in the initial `initially_missing_outputs` and never appeared in `available_outputs` during the trajectory.  
- The `index_accounts` operation succeeded, confirming that prerequisite validation is possible for some tools.  

**Supported Rule**  
- **`map_lines` requires `source_rows` as a prerequisite.**  
  - Attempting `map_lines` without `source_rows` voids the candidate and ends the order (as seen in step 4 of R15).  
  - This aligns with the public instruction that "applying an operation with a missing prerequisite... voids the only candidate and ends the order."  

**Untested Possibilities**  
- Whether `source_rows` could be generated by an unlisted tool or derived from existing outputs (e.g., `base_worksheet`).  
- Whether `source_rows` were implicitly provided by the supplier’s batch but not explicitly named in `starting_stock` (though this is unlikely given the explicit listing of missing outputs).  

**Alternative Explanations**  
- The absence of `source_rows` might indicate a configuration error in the initial worksheet, not a tool limitation.  
- If `source_rows` were required for `map_lines`, but the deliverable (`store_totals`) could be achieved via another path (e.g., aggregation without mapping), the failure might be avoidable. However, the trajectory does not test this.  

**Applicability**  
- Always check for `source_rows` before invoking `map_lines`.  
- If `source_rows` are missing and ungeneratable, the order cannot proceed to `mapped_rows` or `store_totals`.  

**Unresolved Cases**  
- Whether `source_rows` are a supplier-provided input that was omitted from `starting_stock` in this specific case.  
- Whether `map_lines` could be bypassed if `store_totals` could be derived directly from `account_expanded` or `store_expanded` (not tested here).  

**Cited Evidence**  
- Trajectory R15: `map_lines` failure due to missing `source_rows` (step 4).  
- Public instructions: Processing voids for missing prerequisites.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Index Accounts Before Mapping Lines

**Supported Rule:**  
To apply `map_lines` successfully, the prerequisite `index_accounts` must be executed first to generate `account_index`. This is established by the failure in trajectory **R16**, where calling `map_lines` without `account_index` caused an irreversible void (observed in step 4). The `account_index` is likely required for `map_lines` to assign reporting lines accurately, as implied by their respective tool descriptions.

**Applicability:**  
This rule applies when `map_lines` is used in workflows requiring account-to-line mappings. The evidence rules out applying `map_lines` without prior `index_accounts` in this case. However, alternative explanations (e.g., dictionary attachment or period expansion enabling `map_lines`) remain untested and unresolved.

**Untested Possibility:**  
Whether `map_lines` could succeed if `index_accounts` is executed *after* `map_lines` (e.g., if dependencies are not strictly ordered). The current evidence only confirms failure when `index_accounts` is omitted, not when its timing is altered. 

**Cited Observations:**  
- Trajectory R16: `map_lines` caused `candidate_void` after failing to meet prerequisites (no `account_index` present).  
- Initial missing outputs included `account_index`, which was never generated during the episode.
</trajectory_skill>

<trajectory_skill id="R17">


### Skill: Mapping Precedence for Reporting-Line Assignment

**Supported Rule**:  
To deliver `mapped_rows` (assigning reporting lines to source accounts), **`map_lines` must be applied to `source_rows`** before any aggregation or publication. This is a prerequisite for fulfilling the task's required output.

**Applicability**:  
- Observed in trajectory **R17**: The attempt to use `aggregate` failed because `mapped_rows` (the required output) was never generated. The `index_accounts` step completed (`account_index` produced), but `map_lines` was not executed on `source_rows`.  
- The `aggregate` tool requires `mapped_rows` as input (indirectly via dependencies), but this was missing, causing the irreversible failure.

**Untested Possibility**:  
Whether `map_lines` could have been skipped if `source_rows` were already pre-mapped by the supplier’s batch. However, the task explicitly requires assigning reporting lines, implying this step is mandatory.

**Evidence-Ruled-Out Cases**:  
- Using `aggregate` directly on `source_rows` without prior `map_lines` is invalid. The trajectory confirms this leads to `candidate_void`.  
- Publication before `mapped_rows` is completed is invalid, as the terminal outcome shows `correct_submission` was false.

**Unresolved Cases**:  
- Whether `map_lines` can be applied to outputs other than `source_rows` (e.g., expanded groups like `account_expanded`). The trajectory does not test this.  
- If `dictionary_attached` influences `map_lines` prerequisites (e.g., requiring a loaded dictionary for line assignment). This remains unverified.  

**Action Plan**:  
1. Inspect to confirm `source_rows` availability.  
2. Apply `map_lines` to `source_rows` to produce `mapped_rows`.  
3. Publish immediately if `mapped_rows` satisfies the deliverable (no further steps needed).  
4. Avoid `aggregate` unless `store_totals` is explicitly required.  

**Trajectory Reference**:  
- R17: `index_accounts` completed but `map_lines` missing; `aggregate` failed due to missing `mapped_rows`.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Expand Period Group Before Publication**

**Supported Rules:**
- To achieve the required output `period_expanded`, the `expand_period` tool must be applied. The trajectory shows that the publication failed because `period_expanded` was not among the available outputs, despite completing `expand_account` and `expand_store`. This establishes that **`expand_period` is a prerequisite for fulfilling the work order's target**.

**Applicability:**
- This rule applies when the deliverable explicitly requires `period_expanded` as a materialized key. The evidence from trajectory **R18** confirms that omitting `expand_period` results in a failed publication, even if other expansions (e.g., `expand_account`, `expand_store`) are completed.

**Unresolved Cases:**
- The trajectory does not test whether `expand_period` alone is sufficient for publication or if additional steps (e.g., `map_lines`, `aggregate`) are also required. Alternative explanations (e.g., needing `map_lines` before `expand_period`) remain possible but untested in this instance.

**Observations from R18:**
- `expand_period` was never invoked, and `period_expanded` was absent from `available_outputs` at publication time. This directly rules out the possibility of fulfilling the deliverable without `expand_period`.
- The attempt to publish with incomplete outputs (`period_expanded` missing) was rejected, confirming the necessity of this step.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Account Index Dependency**

**Supported Rules:**
- **Publication requires the `account_index` output** (observed in trajectory R19: publication failed despite `source_rows` availability, confirming `account_index` is a mandatory deliverable).
- **`expand_period` unlocks `source_rows`** (trajectory R19: `expand_period` added `source_rows` to available outputs, suggesting it is a prerequisite for downstream processing).
- **`index_accounts` likely generates `account_index`** (implied by the work order's target and the absence of `account_index` in initial/intermediate outputs).

**Applicability:**
- To fulfill the work order, **`index_accounts` must be executed** after ensuring prerequisites (e.g., `source_rows`, `dictionary_attached`, or `account_expanded`).
- **`expand_period` is necessary to expose `source_rows`**, but insufficient alone (as shown by the failed publication in R19).

**Unresolved Cases:**
- Whether **`expand_account` or `load_dictionary`** are prerequisites for `index_accounts` (trajectory R19 did not test these).
- Whether **`map_lines`** (producing `mapped_rows`) is required before or alongside `index_accounts` (no evidence in R19).

**Evidence-Ruled-Out Possibilities:**
- Publishing without `account_index` is invalid (trajectory R19’s failed publication confirms this).
- `expand_period` alone completes the work order (trajectory R19’s publication attempt failed after this step).

**Alternative Explanations:**
- The missing `account_index` could result from untested dependencies (e.g., missing `dictionary_attached` or incomplete account expansions).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**Expand the period group to generate `source_rows`, then publish immediately.**  

#### Observations:  
- In trajectory **R20**, `source_rows` became available after **`expand_period`** (step 3), fulfilling the deliverable requirement.  
- The agent proceeded with unnecessary steps (`map_lines`, `aggregate`) and failed to publish until step 6, resulting in a rejected submission.  

#### Confirmed Rules:  
- **`expand_period`** is required to produce `source_rows`, which is the deliverable.  
- Publishing must occur **after** `source_rows` is available, as it is the only required output for the task.  

#### Untested Possibilities:  
- Whether other outputs (e.g., `mapped_rows`, `store_totals`) are **optional** or **conflicting** with publication.  
- If the publication failure was due to **extra processing** (e.g., `map_lines`, `aggregate`) overriding the deliverable state.  

#### Resolved Cases:  
- **`expand_account`**, **`load_dictionary`**, and **`index_accounts`** are not required for this deliverable (as they were in the initial `starting_stock` or unused).  
- **`map_lines`** and **`aggregate`** do not contribute to the deliverable and may have caused the publication failure.  

#### Notes:  
- A single example (R20) cannot confirm that **all** cases require only `expand_period` and `publish`. Alternative explanations (e.g., deliverable requiring `mapped_rows` instead) remain unresolved.  
- Future tasks should prioritize **minimal processing** and **early publication** once `source_rows` is available.
</trajectory_skill>