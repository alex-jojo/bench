<trajectory_skill id="R01">


### Provisional Skill: Period Expansion for Key Materialization

**Supported Rule**:  
If the required output is `period_expanded` (as in this task's "Period handoff" work order), the necessary action is to apply the `expand_period` tool. This directly produces the required output and satisfies the deliverable.

**Applicability**:  
This rule applies when the target worksheet requires materializing a period key and the `period_expanded` output is explicitly listed as the deliverable. The trajectory confirms that `expand_period` is both sufficient and necessary here, as no other operations (e.g., expanding accounts/stores) were required.

**Unresolved Cases**:  
- This single example does not confirm whether `expand_period` is universally required for all "period key materialization" tasks. Alternative paths (e.g., combining `expand_account` + mapping) might exist in other configurations.  
- The evidence rules out the need for `expand_account`, `expand_store`, or `map_lines` in this specific case, as their outputs were not required or present in the worksheet.

**Trajectory Reference**:  
- **ID**: R01  
- **Observations**: `expand_period` produced `period_expanded`, which was the sole required output. Inspection confirmed availability before publication.  
- **Untested Possibility**: Whether `expand_period` could be replaced by a different sequence (e.g., dictionary loading + mapping) in variants of this task.  

**Note**: This rule is provisional and context-dependent. It does not generalize to tasks requiring `account_expanded` or `store_totals`, which involve different tools and dependencies.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Store Handoff Tasks

**Supported Rule:**  
To achieve the required deliverable of `store_expanded`, the `expand_store` tool **must be applied**. This is confirmed by trajectory **R02**, where `expand_store` was executed, producing `store_expanded` in the available outputs, which enabled successful publication.

**Applicability:**  
- **Required Output:** When the target is `store_expanded`, prioritize `expand_store` as the critical step.  
- **Prerequisites:** Ensure no prior `expand_store` operation exists (to avoid voiding the candidate).  
- **Resource Constraints:** Use `expand_store` before work units deplete (trajectory R02 used 5/7 work units post-expansion).

**Unresolved Cases:**  
- **Optional Steps:** The trajectory included an unnecessary `expand_period` step. While it did not hinder success, it is **not required** for `store_expanded`. This suggests `expand_period` may be optional unless explicitly mandated by the work order.  
- **Alternative Paths:** Could `load_dictionary` or `index_accounts` influence `store_expanded`? Unconfirmed; trajectory R02 did not test this.  

**Evidence Summary:**  
- **Confirmed:** `expand_store` → `store_expanded` (trajectory R02, step 3).  
- **Ruled Out:** `expand_period` is not required for `store_expanded` (trajectory R02 succeeded without it).  
- **Untested:** Whether other tools (e.g., `load_dictionary`) could enable shortcuts or dependencies for `store_expanded`.  

**Action Guidance:**  
Focus on `expand_store` for `store_expanded` deliverables. Avoid redundant expansions unless the work order explicitly demands them.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill for Task `ledger-r02-training-03`

**Supported Rule**  
When the required deliverable is `account_expanded`, the necessary processing step is to execute `expand_account`. This action produces the required output and enables the worksheet to meet the target of materializing original source account codes.

**Applicability**  
This rule applies when the work order explicitly requests `account_expanded` as the deliverable. The trajectory confirms that `expand_account` (step 3) directly generates this output, which was used for successful publication (step 4). No other steps (e.g., `expand_period`, `expand_store`) are strictly required for this deliverable, though they were executed in this case.

**Unresolved Cases**  
- **Untested Possibility**: Could `expand_account` be executed without prior expansions of `period` or `store`? The evidence does not rule this out, as the trajectory’s success relied only on `account_expanded` being available.  
- **Alternative Explanation**: The initial expansions of `period` and `store` might have been redundant in this instance, possibly due to a misunderstanding of dependencies. However, the instructions allow reordering of independent operations, so their inclusion does not invalidate the core rule.

**Observations from Trajectory R03**  
- `expand_account` (step 3) produced `account_expanded`, which was the required output.  
- Publication (step 4) succeeded immediately after this step, confirming that `account_expanded` alone fulfilled the deliverable.  
- Other expansions (`expand_period`, `expand_store`) were performed but were not prerequisites for success.  

**Conclusion**  
The key actionable insight is to prioritize `expand_account` when `account_expanded` is the target. Other expansions may be optional or context-dependent and require further testing.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Account Index Handoff Workflow

**Supported Rule:**  
When the required deliverable is the `account_index`, executing `index_accounts` directly generates the necessary output. If no further processing steps are required, `publish` can be called immediately after `index_accounts` completes, provided the worksheet meets the deliverable criteria.

**Applicability:**  
- **Observed Conditions:** In trajectory R04, the `index_accounts` tool produced the `account_index` (a required output), and `publish` succeeded without needing intermediate expansions or mappings.  
- **Resource State:** The starting_stock included `dictionary_attached` and `base_worksheet`, which were sufficient for `index_accounts` to execute.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** The trajectory confirms that expansions (`expand_account`, `expand_period`, etc.) and mappings (`map_lines`) are not required for this specific deliverable.  
- **Untested:** Whether `load_dictionary` or other tools might be prerequisites in scenarios where the `dictionary_attached` state is absent or incomplete.  

**Unresolved Cases:**  
- A single example (R04) cannot establish that `index_accounts` is universally sufficient for all "account index" deliverables. Alternative workflows involving expansions or additional validations might exist in other contexts.  

**Caveats:**  
- The efficiency score (0.5) indicates redundant steps (e.g., two `inspect` calls) were made, which could be optimized in future tasks.  
- The `publish` step succeeded only after `index_accounts` completed, but the trajectory does not confirm whether `inspect` steps are strictly necessary for publication.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill:  
**When the deliverable requires `mapped_rows` and the worksheet lacks `account_index` and `source_rows`, prioritize `index_accounts` → `expand_account` → `map_lines` → `publish`.**  

#### Observations:  
- Trajectory **R05** successfully achieved the target by first building the `account_index` (via `index_accounts`), then expanding the account group (via `expand_account`), which exposed `source_rows`, enabling `map_lines` to assign reporting lines and produce `mapped_rows`.  
- The sequence reused existing outputs (`dictionary_attached`, `period_expanded`, `store_expanded`) and avoided redundant operations, meeting the deliverable with **4 optimal calls**.  

#### Applicability:  
- This rule applies when:  
  - The required output is `mapped_rows`.  
  - The worksheet lacks `account_index` and `source_rows` (common in "Reporting-line detail" tasks).  
  - No prior expansions or indexes are present.  

#### Unresolved Cases:  
- **Untested possibility**: Could `expand_account` precede `index_accounts` if `source_rows` are already exposed? (Not ruled out here; this trajectory’s success does not confirm or deny this alternative.)  
- **Ruled out**: Directly calling `map_lines` without `account_index` or `source_rows` (as seen in failed episodes where prerequisites were missing).  

#### Notes:  
- A single trajectory cannot confirm this is the *only* valid sequence, but it is a **supported rule** for this instance.  
- Always verify `available_outputs` after expansions to confirm prerequisites for subsequent steps.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill:  
**To deliver reporting-line detail (mapped_rows), first attach the account dictionary (`load_dictionary`), then build the account index (`index_accounts`), followed by assigning reporting lines to postings (`map_lines`). Publication succeeds once `mapped_rows` is available.**

#### Observations:  
- Trajectory **R06** confirms that `load_dictionary` → `index_accounts` → `map_lines` → `publish` achieves the target output (`mapped_rows`) with optimal call efficiency (4/4 steps).  
- The required output `mapped_rows` was produced after `map_lines` and validated by successful publication.  
- No conflicts or voided candidates occurred, indicating prerequisites (e.g., `dictionary_attached`, `account_index`) were met in sequence.  

#### Untested Possibilities vs. Ruled-Out Cases:  
- **Untested**: Alternative orders (e.g., `index_accounts` before `load_dictionary`) or bypassing steps (if prerequisites were already satisfied) are not evaluated here.  
- **Ruled Out**: Applying operations with missing prerequisites (e.g., `map_lines` without `account_index`) would void the candidate, but this was avoided in the trajectory.  

#### Limitations:  
This sequence is provisional; a single example cannot confirm it as an *always* valid rule. Other trajectories may require different steps depending on initial worksheet state or deliverable constraints.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Index-Accounts-Map-Aggregate Workflow for Store Totals

**Supported Rule**:  
When the required deliverable is `store_totals` and the initial worksheet includes `account_expanded`, `period_expanded`, `store_expanded`, and `source_rows`, the sequence **index_accounts → map_lines → aggregate** is sufficient to produce the deliverable, assuming no prior processing of these steps. This applies when `account_index` and `mapped_rows` are initially missing but `dictionary_attached` is present.

**Applicability**:  
- **Trajectory R07** demonstrates this workflow succeeded with 4 calls (optimal) by first building the account index, mapping source rows to reporting lines, and aggregating totals.  
- Prerequisites: `dictionary_attached` must be present (as in R07’s starting_stock) to enable `index_accounts`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `map_lines` or `aggregate` be skipped if prior processing already produced `mapped_rows` or `store_totals`? (Not addressed in R07.)  
- **Evidence-Ruled-Out Case**: Using `expand_account`/`expand_period`/`expand_store` after initial setup is unnecessary if the groups are already expanded (as in R07’s starting_stock).  

**Alternative Explanations**:  
- If `dictionary_attached` were missing, `load_dictionary` would be required before `index_accounts`.  
- Other trajectories might reorder steps (e.g., `inspect` first) if resource constraints or dependencies differ.  

**Caveat**: This rule is provisional and derived from a single successful case (R07). It does not guarantee optimal performance in all scenarios with similar structures.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expand Period, Store, and Account Groups to Enable Source Rows for Publication

**Supported Rules**:  
- **Expanding period, store, and account groups** (via `expand_period`, `expand_store`, `expand_account`) is necessary to unlock `source_rows` for publication.  
- **Publication succeeds** when `source_rows` are available and no further processing is required.  
- **No mapping or aggregation** is needed if `source_rows` are already present in the worksheet (as in this case).  

**Applicability**:  
- This sequence applies when the deliverable requires `source_rows` and the worksheet already contains the supplier's batch with `account_index` and `dictionary_attached`.  
- Trajectory **R08** confirms that expanding groups in this order (period → store → account) enables `source_rows` without invoking `map_lines` or `aggregate`.  

**Unresolved Cases**:  
- **Untested possibility**: Could a different expansion order (e.g., account → period → store) also unlock `source_rows`?  
- **Evidence rules out**: The need for `map_lines` or `aggregate` when `source_rows` are already available in the starting stock.  

**Cited Observations**:  
- After `expand_account` in step 3, `source_rows` appeared in `available_outputs`.  
- Publishing in step 4 succeeded immediately, confirming `source_rows` met the deliverable.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule:**  
To attach the account dictionary (`dictionary_attached`), first expand the account group (`expand_account`) to expose necessary data, then apply `load_dictionary`. This sequence succeeded in trajectory **R09**, where `expand_account` was performed before `load_dictionary`, enabling the required output.

**Applicability:**  
- **Established Conditions:**  
  - `expand_account` must be completed before `load_dictionary` in this instance (observed in R09).  
  - `load_dictionary` directly produces `dictionary_attached`, satisfying the work order target.  
  - Publication (`publish`) is valid once the required output is present, regardless of remaining work units or calls.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `expand_account` is strictly required for `load_dictionary` in all cases (e.g., if `account_expanded` were already present in starting_stock).  
- **Ruled Out:** Using `load_dictionary` without first expanding the account group (as `account_expanded` was missing initially, and `load_dictionary` failed if attempted before expansion).  

**Unresolved Cases:**  
- No evidence confirms whether `expand_account` is universally required for `load_dictionary` or if alternative prerequisites (e.g., `source_rows`) could suffice.  
- No data on conflicts if `load_dictionary` is applied multiple times or after other expansions (e.g., `expand_store`).  

**Trajectory Reference:**  
- **R09** shows `expand_account` → `load_dictionary` → `publish` as a valid path.  
- `inspect` revealed missing `account_expanded` initially, confirming expansion was a missing prerequisite.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Mapping Lines for Reporting-Line Detail

**Supported Rule**:  
When the required deliverable is *mapped_rows* (assigning reporting lines to source accounts), the necessary processing sequence is:  
1. **Expand_store** (to expose store groups)  
2. **Index_accounts** (to link source accounts to supplier keys)  
3. **Expand_account** (to expose account groups)  
4. **Map_lines** (to assign reporting lines)  
5. **Publish** (once *mapped_rows* is available).  

**Applicability**:  
This sequence applies when the starting_stock includes *period_expanded* and *dictionary_attached*, as seen in trajectory **R10**. The steps reuse existing outputs (e.g., *period_expanded*) and ensure prerequisites (e.g., *account_index*, *source_rows*) are met before mapping.  

**Observations from R10**:  
- *Expand_store* and *index_accounts* enabled access to account and source data.  
- *Expand_account* revealed *source_rows*, a prerequisite for *map_lines*.  
- *Map_lines* directly produced the required *mapped_rows*, enabling publication.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Alternative orders (e.g., *expand_account* before *index_accounts*) or skipping expansions if data is already exposed.  
- **Ruled Out**: Attempting *map_lines* without *source_rows* (prerequisite) or *account_index* (required for mapping logic).  

**Limitations**:  
A single trajectory cannot confirm this is the *only* valid sequence. Other configurations (e.g., missing *dictionary_attached*) might require different steps. Always verify prerequisites via *inspect* before applying irreversible operations.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill:  
**Expanding the store (`expand_store`) requires prerequisite processing steps before it can be applied.**  

#### Observations from Trajectory R11:  
- The attempt to call `expand_store` (Step 4) **voided the candidate** and ended the order.  
- At that point, the worksheet had only `base_worksheet`, `dictionary_attached`, and `account_index` available (no `mapped_rows` or `account_expanded`).  
- The failure suggests that `expand_store` depends on unmet prerequisites (e.g., `mapped_rows` from `map_lines` or `account_expanded` from `expand_account`).  

#### Evidence Rules Out:  
- Directly calling `expand_store` **without prior mapping** (`map_lines`) or **account expansion** (`expand_account`).  

#### Untested Possibilities:  
- Whether `expand_store` could succeed if preceded by `expand_account` (to resolve account groupings) or `map_lines` (to prepare source rows).  
- Whether `index_accounts` alone (without `load_dictionary`) could satisfy prerequisites for `expand_store`.  

#### Applicability:  
This rule applies to tasks requiring `store_expanded` as a deliverable. Always verify that prerequisites like `mapped_rows` or `account_expanded` are present before invoking `expand_store`.  

#### Unresolved Cases:  
- The exact dependency chain for `expand_store` (e.g., whether `account_expanded` or `mapped_rows` is required).  
- Whether `load_dictionary` and `index_accounts` are sufficient for `expand_store` without further steps.  

**Cited Trajectory:** R11 (Step 4: `expand_store` voided due to missing prerequisites).
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Account Index Prerequisite

**Supported Rule:**  
To execute `index_accounts` successfully, the `load_dictionary` tool must be called first to attach the account dictionary (`dictionary_attached`). This is required because the trajectory shows that attempting `index_accounts` without `dictionary_attached` resulted in an irreversible failure (candidate_void).

**Applicability:**  
- **Established by observations:** In trajectory R12, the failure of `index_accounts` occurred after expanding `account_expanded` and `source_rows` were available, but `dictionary_attached` was never produced. This confirms that `dictionary_attached` is a prerequisite for `index_accounts`.  
- **Untested possibilities:** Other prerequisites (e.g., `period_expanded` or `store_expanded`) might also be required, but the evidence here does not rule them out.  

**Unresolved Cases:**  
- A single example cannot confirm that `load_dictionary` is the *only* prerequisite for `index_accounts`. Alternative explanations (e.g., missing `source_rows` or incomplete expansions) are not ruled out here.  

**Citation:**  
- Trajectory R12: `index_accounts` failed after step 3, when `dictionary_attached` was absent.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Account Expansion Dependency

**Supported Rule**:  
Expanding an account group (`expand_account`) requires the `account_index` to be established first. The trajectory shows that attempting `expand_account` without this prerequisite caused a voided candidate (step 4), indicating a dependency on prior indexing.

**Applicability**:  
This rule applies when the worksheet lacks `account_index` in `available_outputs` before calling `expand_account`. The failure in R13 confirms that missing this prerequisite invalidates the operation.

**Unresolved Cases**:  
- Whether `map_lines` or `load_dictionary` are also prerequisites for `expand_account` remains untested. The trajectory does not confirm or rule out these dependencies.  
- The role of `period_expanded` (successfully applied in step 2) in enabling or conflicting with `expand_account` is unclear.  

**Observations**:  
- In R13, `expand_period` succeeded but `expand_account` failed, establishing that `account_index` was missing.  
- The terminal state shows `account_expanded` was never produced, confirming the failure to meet the required output.  

**Alternative Explanations**:  
- The failure might also stem from missing `source_rows` or incomplete dictionary mapping, though these were not explicitly tested in this trajectory.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: **Prerequisite Expansion for Dictionary Attachment**

**Observations from Trajectory R14**  
- Attempting `load_dictionary` failed immediately after only `expand_period` was completed, suggesting that incomplete expansions (missing `expand_account`/`expand_store`) may have caused the void.  
- The terminal outcome confirms that processing steps must respect dependencies: `load_dictionary` likely requires all exposed groups (account, period, store) to be expanded first, as per the tool's implicit prerequisites.  

**Supported Rule**  
- **Untested possibility**: Expanding all three groups (`expand_account`, `expand_period`, `expand_store`) *before* `load_dictionary` might succeed (not confirmed here).  
- **Evidence rules out**: Calling `load_dictionary` without fully expanding all required groups (as in R14) permanently voids the candidate.  

**Unresolved Cases**  
- Whether partial expansions (e.g., only `expand_account` and `expand_store`) suffice for `load_dictionary` remains untested.  
- The trajectory does not confirm if `map_lines` or `index_accounts` are required prior to dictionary attachment.  

**Applicability**  
This rule applies to tasks requiring dictionary attachment in workflows with nested group expansions. Future steps should prioritize full group expansion before dictionary operations.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Prerequisite Validation for Mapping Operations

**Observations Establish:**  
In trajectory R15, the `map_lines` operation failed with a `candidate_void` after producing `account_index` via `index_accounts`. This suggests that `map_lines` requires prerequisites not yet fulfilled, likely `source_rows` (explicitly listed as initially missing). The failure occurred despite `account_index` being present, indicating that `source_rows` (or another untested dependency) was absent when `map_lines` was invoked.

**Untested Possibility vs. Ruled-Out Cases:**  
- **Ruled Out:** The trajectory confirms that `index_accounts` alone is insufficient to enable `map_lines`.  
- **Untested:** Whether other prerequisites (e.g., `account_expanded`, `period_expanded`, or `store_expanded`) might also be required for `map_lines` remains unverified.  

**Applicability & Alternatives:**  
This rule applies to workflows requiring `map_lines`: ensure `source_rows` are available before invocation. However, the single failure in R15 does not rule out other dependencies or edge cases (e.g., incomplete expansions). Alternative explanations (e.g., missing `account_expanded` or insufficient work units) cannot be excluded without further evidence.  

**Cited Trajectory:** R15 (steps 2–4).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Account Index Prerequisite for Mapping Lines

**Observations:**
- In trajectory **R16**, the `expand_account` and `load_dictionary` steps completed successfully, adding `account_expanded`, `source_rows`, and `dictionary_attached` to available outputs. 
- However, invoking `map_lines` resulted in an irreversible failure (`candidate_void`), indicating a missing prerequisite. 
- The `index_accounts` tool (which produces `account_index`) was never executed in this trajectory, suggesting its output is required for `map_lines` to succeed.

**Supported Rule:**
- **`map_lines` requires `account_index` as a prerequisite.** The failure at step 4 implies that without the account index (produced by `index_accounts`), mapping lines cannot proceed.

**Applicability:**
- This rule applies when `map_lines` is invoked without prior execution of `index_accounts`. The trajectory confirms that `account_index` is not automatically generated by other steps (e.g., `expand_account` or `load_dictionary`).

**Unresolved Cases:**
- Whether `dictionary_attached` or other outputs (e.g., `period_expanded`) are also prerequisites for `map_lines` remains untested in this case. The evidence only rules out the absence of `account_index`.

**Alternative Explanations:**
- The failure could theoretically stem from another missing dependency (e.g., incomplete expansions), but the trajectory explicitly shows `source_rows` were available. The most direct missing dependency is `account_index`. 

**Trajectory Reference:**
- **R16**: `map_lines` failed after `expand_account` and `load_dictionary` succeeded, confirming `account_index` is required but unproduced.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Prerequisite Validation for Aggregation

**Supported Rule:**  
Aggregation (`aggregate`) requires `mapped_rows` as a prerequisite. Attempting to use `aggregate` before `map_lines` completes voids the candidate, as observed in trajectory **R17** (step 4). The failure occurred when `aggregate` was called with `mapped_rows` still missing from available outputs.

**Applicability:**  
- **Established:** The evidence rules out using `aggregate` before `map_lines` is executed.  
- **Untested Possibility:** Whether `aggregate` could succeed if called *after* `map_lines` completes (producing `mapped_rows`).  

**Unresolved Cases:**  
- No evidence confirms if `aggregate` is required for the deliverable (target is `mapped_rows`, not `store_totals`).  
- Alternative paths (e.g., skipping aggregation) remain untested.  

**Observations Cited:**  
- Trajectory **R17** failed at step 4 when `aggregate` was called with `mapped_rows` absent.  
- `index_accounts` (step 2) completed successfully, but `map_lines` was never invoked.  

**Actionable Insight:**  
Prioritize `map_lines` to generate `mapped_rows` before considering `aggregate`. Inspection (`inspect`) can validate prerequisite availability.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Account Expansion for Handoff Deliverables

**Supported Rule**:  
When the required deliverable is `account_expanded` (e.g., "Hand off the worksheet with original source account codes materialized"), **expanding the account group** via `expand_account` is necessary to generate the required output. This is evidenced by the failure in trajectory **R18**, where expanding `period` and `store` groups did not satisfy the publication requirement, as `account_expanded` was missing from `available_outputs` at publication time.

**Applicability**:  
This rule applies when the target deliverable explicitly requires `account_expanded` and the starting stock includes prerequisites like `account_index` and `dictionary_attached` (as in R18). The failure to publish in R18 confirms that `account_expanded` is a mandatory precondition for successful publication in this context.

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: Expanding non-account groups (e.g., `period`, `store`) alone is insufficient to meet a deliverable requiring `account_expanded`. Trajectory R18’s rejected publication after expanding `period` and `store` confirms this.  
- **Untested**: Whether `expand_account` could succeed if prerequisites (e.g., `account_index`, `dictionary_attached`) are already present. The trajectory does not test this directly, as `expand_account` was never invoked.

**Alternative Explanations**:  
The failure in R18 might also stem from missing prerequisites for `expand_account` (e.g., incomplete account indexing or dictionary attachment). However, the starting stock explicitly lists `account_index` and `dictionary_attached`, so this is unlikely. The skill remains focused on the necessity of `account_expanded` for the deliverable, preserving alternative dependencies (e.g., resource constraints, order of operations) as unresolved cases.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Account Index Handoff Workflow

**Supported Rules:**
- **Expand Account First:** To generate `source_rows`, use `expand_account` before indexing. Observations (R19, step 2) confirm that `expand_account` produces `account_expanded` and `source_rows`, which are prerequisites for indexing.
- **Index Accounts Next:** The `index_accounts` tool must be applied after `expand_account` to produce the required `account_index` output. The failed publication (R19, step 4) demonstrates that `account_index` was missing, ruling out direct publication without this step.
- **Publication Dependency:** `publish` requires the `account_index` output to be present. The terminal outcome (R19) confirms that the task failed due to incomplete required outputs, specifically `account_index`.

**Applicability:**
- This workflow applies to work orders targeting `account_index` delivery. The trajectory shows that `expand_account` and `index_accounts` are necessary steps in this context.
- Reordering steps (e.g., skipping `expand_account`) would fail due to missing prerequisites, as evidenced by the irreversible failure in R19 when attempting to publish without `account_index`.

**Unresolved Cases:**
- Alternative paths (e.g., using `load_dictionary` or `map_lines`) were not tested in this trajectory and remain unproven. Their relevance to `account_index` generation is unclear.
- The role of `work_units` in this specific workflow is not confirmed, as the trajectory did not exhaust resources.

**Cited Evidence:**
- R19: `expand_account` produced `source_rows` (step 2).
- R19: Publication failed due to missing `account_index` (terminal outcome).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Avoid Mapping When Source Rows Are Required**

#### Supported Rules:
- **Observation**: In trajectory R20, the required output was `source_rows`, but the `map_lines` tool was applied, which replaces `source_rows` with `mapped_rows`. This caused the publication to fail because `source_rows` were no longer available when `publish` was called.
- **Applicability**: When the required deliverable explicitly demands `source_rows`, the `map_lines` tool should not be used. Mapping is incompatible with preserving `source_rows` due to its replacement behavior.

#### Unresolved Cases:
- **Untested Possibility**: If the work order required `mapped_rows` instead of `source_rows`, `map_lines` would be necessary. However, this case was not tested here.
- **Alternative Explanation**: The `source_rows` might have been generated by the base worksheet or another untested step, but the trajectory shows they were overwritten by `map_lines`.

#### Evidence:
- Trajectory R20: `map_lines` was applied after `source_rows` were available (step 3), but `source_rows` disappeared from available outputs after step 4. The failed `publish` (step 6) occurred because `source_rows` were no longer present.
- The `map_lines` tool's description explicitly states it replaces `source_rows` with `mapped_rows`, confirming the conflict. 

This skill emphasizes checking required outputs before applying irreversible transformations like mapping.
</trajectory_skill>