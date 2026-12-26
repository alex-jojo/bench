<trajectory_skill id="R01">


### Provisional Skill: Period Expansion for Handoff

**Supported Rule**:  
When the required deliverable is `period_expanded` (e.g., "Period handoff"), **expanding the period group** using the `expand_period` tool directly fulfills the target. This is evidenced by trajectory **R01**, where applying `expand_period` added `period_expanded` to available outputs, enabling successful publication without further steps.

**Applicability**:  
This rule applies when:  
- The work order explicitly requires `period_expanded` as the output.  
- The base worksheet is already present (as in `starting_stock`).  
- No prior processing (e.g., `map_lines`, `aggregate`) is required to generate intermediate data.  

**Unresolved Cases**:  
- **Untested possibilities**: Trajectory R01 does not confirm whether other operations (e.g., `expand_account`, `load_dictionary`) might also produce `period_expanded` indirectly.  
- **Evidence rules out**: The need for `map_lines` or `aggregate` in this specific case, as their outputs (`mapped_rows`, `store_totals`) were not required for publication.  

**Caveat**:  
A single example cannot establish an "always" rule. This skill is provisional and context-dependent. For instance, if the worksheet required grouping by `store` or `account`, `expand_store` or `expand_account` might be necessary instead.  

**Trajectory Reference**:  
- **R01**: `expand_period` succeeded with 1 call, meeting the target `period_expanded` and allowing publication.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Expand Account Group for Materialized Source Accounts

**Supported Rule**:  
To fulfill a work order requiring `account_expanded` (materialized source account codes), **apply `expand_account`** after ensuring `account_index` is available. This was confirmed in trajectory **R02**, where `expand_account` produced the required output, enabling successful publication.

**Applicability**:  
- **Required when**: The deliverable explicitly needs `account_expanded` (e.g., "hand off worksheet with original source account codes materialized").  
- **Prerequisite**: `account_index` must already exist (as in starting_stock).  
- **Independence**: Other expansions (e.g., `expand_period`) are **not required** for this target, though they may be performed if present in the worksheet.  

**Unresolved Cases**:  
- **Untested possibility**: Could `expand_account` be skipped if `account_expanded` is already present in starting_stock? (Not tested here.)  
- **Alternative explanation**: The `expand_period` step in R02 may have been redundant for this task but did not interfere with success.  

**Evidence**:  
- Trajectory **R02** shows `expand_account` directly enabled publication after producing `account_expanded`.  
- The evidence **rules out** the need for `map_lines` or `aggregate` in this case, as they were not used.  

**Preserve Alternatives**:  
Other expansions (e.g., `expand_store`) may be valid in different contexts but are not required here.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Store Group Expansion for Key Materialization

**Supported Rule**:  
When the required deliverable is `store_expanded` (e.g., "store key materialized on its records"), expanding the store group via `expand_store` directly achieves the target output. This was confirmed in trajectory **R03**, where `expand_store` produced `store_expanded` in Step 3, enabling successful publication in Step 4.

**Applicability**:  
This rule applies when the worksheet lacks `store_expanded` and no prior processing has voided the candidate. The trajectory shows that expanding the store group is a valid path to meet the deliverable without requiring intermediate steps like aggregation or mapping.

**Unresolved Cases**:  
- **Untested Possibilities**: Could other operations (e.g., `aggregate` or `map_lines`) also produce `store_expanded` under different conditions?  
- **Evidence-Ruled-Out Cases**: The trajectory does not require `aggregate` or `map_lines` to fulfill the deliverable, suggesting they are unnecessary here. However, this does not rule out scenarios where they might be required for different deliverables or data configurations.

**Alternative Explanations**:  
The success in R03 might depend on the initial worksheet state (e.g., `source_rows` already present). If `source_rows` were missing, `expand_store` might fail, requiring prior expansions or data preparation. No such failure was observed here.  

**Cited Evidence**:  
- Trajectory **R03** Steps 3–4: `expand_store` → `store_expanded` → `publish` (accepted).  
- Observations confirm `store_expanded` was the final required output, with no conflicting operations applied.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Dictionary Attachment Protocol

**Supported Rule:**  
When the required output is `dictionary_attached`, the correct action is to invoke the `load_dictionary` tool. This is confirmed by trajectory R04, where `load_dictionary` successfully produced `dictionary_attached`, enabling publication. The observation shows that this step was both necessary and sufficient for task completion.

**Applicability:**  
This rule applies when the work order explicitly targets attaching an account dictionary (`dictionary_attached`) and the initial state lacks this output (as in R04, where `dictionary_attached` was initially missing). The `load_dictionary` tool is the only available mechanism to achieve this output.

**Unresolved Cases:**  
- **Untested Possibility:** If the dictionary were already attached via a supplier-provided batch, `load_dictionary` might be redundant. However, the initial state in R04 explicitly excluded `dictionary_attached`, so this scenario remains untested.  
- **Alternative Explanations:** No other tool in the interface produces `dictionary_attached`, ruling out alternatives. The task’s success in R04 depends solely on `load_dictionary`, with no evidence of prior attachment or bypass methods.

**Observations from R04:**  
- `load_dictionary` completed successfully, adding `dictionary_attached` to available outputs.  
- Inspection steps validated the output’s presence before publication.  
- The task succeeded with minimal calls (4 total, 2 necessary: `load_dictionary` + `publish`).  

**Conclusion:**  
This skill prioritizes `load_dictionary` for dictionary attachment tasks, aligning with the tool’s explicit purpose and the trajectory’s outcome. It avoids overgeneralization by acknowledging dependencies on initial state and tool-specific outputs.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill:  
**When the required deliverable is "mapped_rows" and the starting_stock includes "account_expanded", "period_expanded", and "account_index", the sequence `load_dictionary → expand_store → map_lines → publish` achieves the target with optimal call efficiency.**

#### Observations:  
- **Established conditions**:  
  - The trajectory successfully produced `mapped_rows` after `load_dictionary` (to attach the account dictionary), `expand_store` (to expose `source_rows`), and `map_lines` (to assign reporting lines).  
  - Publication was accepted (`task_success: true`) with no voided candidates or irreversibly failed steps.  
  - The initial `starting_stock` included prerequisites (`account_expanded`, `period_expanded`, `account_index`), reducing redundant processing.  

- **Untested possibilities**:  
  - Whether `expand_account` or `expand_period` could substitute for `expand_store` in this case (e.g., if `source_rows` were already accessible via another expansion).  
  - Whether `index_accounts` could be omitted if the supplier’s batch already provided a valid `account_index`.  

- **Evidence rules out**:  
  - Redundant calls to `inspect` or `aggregate` (not used here, as `mapped_rows` was the sole required output).  
  - Premature publication before `mapped_rows` was generated.  

#### Applicability:  
This sequence applies when the deliverable requires mapping source rows to reporting lines, and the worksheet lacks `source_rows` or a dictionary. Alternative paths may exist if `source_rows` are already exposed or if `load_dictionary` is unnecessary.  

#### Unresolved Cases:  
- Whether `expand_store` is strictly required if `source_rows` are already present in `starting_stock`.  
- How resource constraints (e.g., limited work units) might alter the optimal sequence in other scenarios.  

**Trajectory ID**: R05.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Mapping Workflow for Reporting-line Detail

**Supported Rule**:  
When the deliverable requires `mapped_rows` (assigning reporting lines to postings), the sequence **`index_accounts` → `load_dictionary` → `map_lines` → `publish`** is sufficient to complete the task optimally, assuming prerequisites (`source_rows`, `account_expanded`, etc.) are already present in the worksheet. This path uses exactly 4 calls and meets the target output.

**Applicability**:  
- **Confirmed**: In this case, `map_lines` directly produces the required `mapped_rows`, and no further processing (e.g., `aggregate`) is needed.  
- **Untested**: Whether alternative sequences (e.g., reordering `load_dictionary` and `index_accounts`) or additional steps (e.g., expanding groups) could also achieve the goal.  

**Unresolved Cases**:  
- **Ruled Out**: Aggregation (`aggregate`) is unnecessary here because the deliverable does not require `store_totals`.  
- **Untested**: Scenarios where the worksheet lacks prerequisites (e.g., missing `source_rows`) or where the deliverable requires both `mapped_rows` and `store_totals`.  

**Observations**:  
- Trajectory **R06** successfully used 4 calls with no wasted work units, confirming the efficiency of this sequence.  
- The `inspect` tool was not needed, as the required outputs were inferred from the initial state and processing steps.  

**Alternative Explanations**:  
- If `store_totals` were required, `aggregate` would need to be applied after `map_lines`.  
- Expansions (`expand_account`, etc.) may be redundant if groups are already open in the initial worksheet.  

This skill applies to tasks with identical prerequisites and deliverables. New cases may require validation.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Load Dictionary → Map Lines → Aggregate → Publish**

**Observations Establish:**  
- The deliverable `store_totals` requires **`mapped_rows`** (produced by `map_lines`) as a prerequisite.  
- `map_lines` depends on **`dictionary_attached`** (from `load_dictionary`) to assign reporting lines.  
- Aggregation (`aggregate`) must occur after mapping and expansion steps (e.g., `expand_store`, `expand_period`), as seen in the trajectory.  
- Publication succeeds only when all required outputs (`store_totals`, `mapped_rows`, `dictionary_attached`) are present.  

**Untested Possibility:**  
- Whether `expand_account` or `index_accounts` could be reordered without affecting the outcome (not tested in this trajectory).  

**Evidence Rules Out:**  
- Applying `aggregate` before `map_lines` (trajectory shows `map_lines` is required to generate input for aggregation).  
- Publishing without completing all required outputs (`store_totals`, `mapped_rows`).  

**Limitations:**  
- This sequence worked for this task, but dependencies may vary in other cases (e.g., if `expand_store` were required before `map_lines`).  
- No evidence confirms `load_dictionary` is universally required before `map_lines`—only that it was necessary here.  

**Trajectory ID:** R07.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expanding Period, Account, and Store Groups Enables Source Rows for Publication

**Supported Rules:**
- **Expanding period, account, and store groups** (via `expand_period`, `expand_account`, `expand_store`) **unlocks** the `source_rows` required for the deliverable. This was observed in trajectory **R08**, where these expansions made `source_rows` available, enabling successful publication without needing `map_lines` or `aggregate`.
- **Publication is valid** when `source_rows` are present, even if other outputs like `mapped_rows` or `store_totals` are missing. The terminal outcome in R08 confirms this.

**Applicability:**
- This sequence applies when the **target deliverable** is to "deliver one original posting per row with its period, store, source account, and signed amount" (as in R08's `work_order_id`: `ledger-r08-training-08`).
- Assumes **starting_stock** includes `account_index` and `dictionary_attached`, which were present in R08 and likely pre-enable group expansions.

**Unresolved Cases:**
- **Untested possibilities**: Whether `source_rows` could also be generated via `map_lines` or if `index_accounts`/`load_dictionary` are ever required for this deliverable. R08's success does not rule these out but suggests they may be redundant here.
- **Alternative explanations**: The availability of `source_rows` after expansions might depend on the supplier's base worksheet structure, which is not fully specified. Other trajectories might require different steps if the base data is incomplete.

**Caveats:**
- A single example (R08) **cannot establish an "always" rule**. This skill is provisional and context-dependent on the worksheet's initial state and deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Store Expansion Precedes Account Indexing

**Supported Rule**:  
To generate the `account_index` output, the `expand_store` operation must be executed first to unlock `source_rows` data. This is evidenced by trajectory **R09**, where `expand_store` (Step 2) was called before `index_accounts` (Step 3), enabling the required output `account_index` to be produced. The observation confirms that `source_rows` became available only after `expand_store` completed.

**Applicability**:  
This rule applies when the `account_index` is a required output and `source_rows` are not already present in the worksheet. The trajectory shows that `expand_store` is a prerequisite for `index_accounts` in this context.

**Unresolved Cases**:  
- **Untested Possibility**: Whether `expand_account` or `expand_period` might also unlock prerequisites for `index_accounts` in other configurations (not tested in this trajectory).  
- **Evidence-Ruled-Out Case**: The need to call `expand_store` *after* `index_accounts` is ruled out here, as attempting `index_accounts` without `source_rows` would void the candidate (per public instructions).  

**Alternative Explanations**:  
Other trajectories might require different expansion orders or additional steps (e.g., `load_dictionary` or `map_lines`) depending on the deliverable. This instance does not confirm universal dependencies beyond the store expansion → account indexing sequence.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: *Expand Account and Store, Load Dictionary, Map Lines, Then Publish*

**Supported Rules**  
- **Expand `account` and `store` groups** first to unlock `source_rows` and `account_expanded`, which are prerequisites for mapping.  
- **Load the dictionary** (`load_dictionary`) before mapping to ensure account definitions are attached.  
- **Map lines** (`map_lines`) directly produces the required `mapped_rows` output for this deliverable.  
- **Publish immediately** after `mapped_rows` is available, as no further processing is needed.  

**Applicability**  
This sequence works when the starting stock includes `account_index` and `period_expanded`, and the deliverable is `mapped_rows`. The trajectory confirms that expanding `account` and `store`, followed by `map_lines`, achieves the goal in 5 calls (optimal).  

**Unresolved Cases**  
- No evidence here about dependencies if `account_index` is missing or if the deliverable requires aggregation (`store_totals`).  
- Alternative paths (e.g., reordering expansions or skipping `load_dictionary`) are untested but not ruled out by this case.  

**Cited Evidence**  
- Trajectory **R10** shows `expand_account` → `load_dictionary` → `expand_store` → `map_lines` → `publish` succeeds with `mapped_rows` (step 4 observation).  
- `map_lines` is the only operation producing `mapped_rows` (tool description).  
- No conflicts with starting_stock items (`account_index`, `period_expanded`) in this case.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Account Expansion Prerequisites

**Observations from Trajectory R11:**  
- Attempting `expand_account` after `index_accounts` and `load_dictionary` resulted in a **candidate_void** (terminal failure).  
- The required output `account_expanded` was not generated, and the order ended prematurely.  
- The `expand_account` tool requires an **exposed account group** (per its description), but this condition was not met despite prior steps.  

**Supported Rule:**  
- `expand_account` **must be applied only when the account group is explicitly exposed** on the worksheet. The steps `index_accounts` and `load_dictionary` do not guarantee exposure of the account group.  

**Untested Possibility:**  
- The account group might become exposed via a different sequence (e.g., via `map_lines` or `aggregate`), but this is not confirmed by the evidence.  

**Evidence-Ruled-Out Case:**  
- The account group was **not exposed** at the time of `expand_account`, rendering the operation invalid.  

**Alternative Explanations Preserved:**  
- The exposure of the account group could depend on untested dependencies (e.g., `source_rows` or `mapped_rows` being present).  

**Actionable Insight:**  
Always verify the exposure of the target group (via inspection or prior steps) before applying expansion tools like `expand_account`.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Dependency

**Supported Rule**:  
To successfully attach the account dictionary (`dictionary_attached`), the `index_accounts` operation must be completed before invoking `load_dictionary`. This ensures the batch index linking source accounts to supplier records is available as a prerequisite.

**Applicability**:  
Observed in trajectory **R12**: The attempt to call `load_dictionary` failed after expanding account groups but before indexing accounts. This aligns with the rule that missing prerequisites (like `account_index`) void the candidate.

**Unresolved Cases**:  
- No evidence confirms whether `index_accounts` is strictly required for `load_dictionary` in all scenarios. Alternative paths (e.g., dictionary attachment without indexing) remain untested.  
- The trajectory does not clarify if `load_dictionary` could succeed with other prerequisites (e.g., `mapped_rows` or `store_totals`).  

**Key Observations**:  
- `load_dictionary` failed when called after `expand_account` and `expand_store` but before `index_accounts`.  
- The required output `dictionary_attached` was never achieved in this episode.  

**Actionable Insight**:  
Prioritize `index_accounts` before `load_dictionary` to satisfy prerequisites for dictionary attachment.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Account Expansion Precedent for Store Expansion

**Supported Rule**:  
Expanding the store group (`expand_store`) requires prior expansion of the account group (`expand_account`). Trajectory **R13** demonstrates that attempting `expand_store` without first expanding the account group voids the candidate (observed in step 4). This establishes that **account expansion is a prerequisite** for store expansion in this workflow.

**Applicability**:  
This rule applies when the required output is `store_expanded` and the worksheet lacks `account_expanded`. The failure in R13 confirms that skipping `expand_account` invalidates `expand_store`.

**Unresolved Cases**:  
- Alternative prerequisites (e.g., `map_lines` or `load_dictionary`) are not tested in this trajectory.  
- The necessity of `expand_period` for store expansion remains unproven, as it was executed but not validated as a dependency.  

**Observations from R13**:  
- `expand_store` failed after `expand_period` (steps 2–4), indicating the account group was not expanded.  
- The starting stock included `account_index`, but `account_expanded` was missing, suggesting `expand_account` was unexecuted.  

**Conclusion**:  
To avoid voiding the candidate, prioritize `expand_account` before `expand_store`. This aligns with the dependency structure implied by the failed attempt in R13.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Indexing Accounts Requires Dictionary Attachment

**Supported Rule:**  
The `index_accounts` operation must be preceded by `load_dictionary` to attach the account dictionary. The trajectory shows that attempting `index_accounts` without this prerequisite caused a permanent void (observed in step 4). This establishes that the dictionary is necessary for indexing.

**Applicability:**  
If `dictionary_attached` is missing, `index_accounts` will fail. This is critical for workflows requiring account indexing, as the dictionary provides mapping data.

**Unresolved Cases:**  
- **Untested Possibility:** Could `index_accounts` succeed if `load_dictionary` is applied *after* `index_accounts`? The evidence does not rule this out, but the single-use nature of processing suggests prerequisites must be met before the operation.  
- **Alternative Explanation:** The failure might stem from an incomplete or invalid `account_index` (already present in starting_stock), but this is not confirmed. The trajectory does not test this hypothesis.

**Observations from R14:**  
- `index_accounts` caused a void, confirming it requires unmet prerequisites.  
- `load_dictionary` was never attempted, leaving its role untested.  
- The required output `source_rows` was never generated, indicating the workflow failed before publication.  

**Actionable Insight:**  
Always verify `dictionary_attached` exists before invoking `index_accounts`. This avoids voiding the candidate and ensures indexing can proceed.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Mapping Dependency on Source Rows

**Supported Rule:**  
The `map_lines` operation requires `source_rows` to be present in the worksheet. If `source_rows` are missing, applying `map_lines` voids the candidate and ends the order.

**Applicability:**  
- Observed in trajectory **R15**: The attempt to call `map_lines` failed because `source_rows` were not in the `available_outputs` list. This matches the tool's description, which implies `source_rows` are a prerequisite for assigning reporting lines.  
- The `starting_stock` and `available_outputs` in R15 did not include `source_rows`, confirming the dependency.

**Unresolved Cases:**  
- It is untested whether `source_rows` could be generated by another operation not included in the current toolset (e.g., via a supplier batch or expansion tool). However, the evidence rules out using `map_lines` without explicitly available `source_rows`.

**Actionable Insight:**  
Always verify that `source_rows` are present before invoking `map_lines`. If absent, prior steps (e.g., expansions or supplier batches) must be checked for implicit generation.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Dictionary Attachment Precedes Mapping

**Supported Rule**:  
To apply `map_lines`, the `load_dictionary` operation must first be executed to attach the account dictionary. This is inferred from the failure in trajectory **R16**, where `map_lines` caused an irreversible void despite having `source_rows` and `account_index` available. The absence of `dictionary_attached` in the available outputs at step 4 suggests this prerequisite was unmet.

**Applicability**:  
This rule applies when `map_lines` is required to assign reporting lines, as the dictionary likely provides necessary account-to-line mappings. The evidence rules out proceeding to `map_lines` without `dictionary_attached` in this case.

**Unresolved Cases**:  
- Whether `load_dictionary` is universally required for `map_lines` (this example alone cannot confirm or refute alternative workflows).  
- Whether other prerequisites (e.g., `account_index`) might independently suffice if the dictionary is not used.  

**Observations**:  
- Trajectory **R16** failed at step 4 due to `map_lines` triggering a void, with `dictionary_attached` missing from available outputs.  
- Correct steps would require inserting `load_dictionary` before `map_lines` to satisfy dependencies.  

**Alternative Explanations**:  
- The failure might stem from a different missing prerequisite (e.g., incomplete account expansions), but the absence of `dictionary_attached` is the most directly supported explanation here.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Dictionary-Driven Mapping for Reporting Lines

**Supported Rules:**
- **Load dictionary first**: The `load_dictionary` tool must be executed before `map_lines` to ensure account mappings are defined. This is confirmed by the successful attachment of `dictionary_attached` in step 2, which precedes any mapping attempt.
- **Map lines to meet deliverable**: The required output `mapped_rows` is produced by `map_lines`, which depends on `source_rows` (present in starting_stock) and the loaded dictionary. This aligns with the work order's goal of assigning reporting lines to postings.

**Applicability:**
- This sequence applies when the deliverable is `mapped_rows` and the worksheet includes `source_rows` but lacks `dictionary_attached`. The trajectory shows that failing to load the dictionary (step 2) would prevent valid mapping, while skipping `map_lines` (as in the failed aggregate step) violates the dependency chain.

**Unresolved Cases:**
- **Aggregation dependency**: The failed `aggregate` call (step 4) suggests that aggregating `store_totals` may require `mapped_rows` as input, but this is untested in the trajectory. The evidence only rules out aggregating without prior mapping.
- **Alternative paths**: The trajectory does not confirm whether `publish` could succeed with only `mapped_rows` (the deliverable) without aggregation. This remains an open possibility.

**Cited Observations:**
- Trajectory R17: `load_dictionary` (step 2) successfully attaches the dictionary, enabling subsequent mapping.
- Trajectory R17: Attempting `aggregate` (step 4) fails due to irreversible voiding, indicating missing prerequisites (likely `mapped_rows` or `store_expanded`).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Store Expansion Dependency

**Supported Rule:**  
To achieve the required `store_expanded` output for the "Store handoff" work order, the `expand_store` operation must be executed. This is evidenced by the failed publication in trajectory **R18**, where `store_expanded` was missing from available outputs despite completing `expand_account` and `expand_period`.

**Applicability:**  
- The work order explicitly requires `store_expanded` as the deliverable.  
- The trajectory shows that `expand_store` was never invoked, leaving the required output incomplete.  
- Inspection steps confirm that `store_expanded` was not present in available outputs at the time of publication.  

**Unresolved Cases:**  
- The trajectory does not test whether `expand_store` would succeed if executed, as the order ended after the failed publication.  
- Alternative dependencies (e.g., needing `mapped_rows` or `store_totals` first) remain untested.  

**Evidence Rules Out:**  
- Completing only `expand_account` and `expand_period` suffices for publication (the attempt failed, confirming `store_expanded` was missing).  

**Observations from R18:**  
- After steps 2–3, available outputs included `account_expanded` and `period_expanded`, but not `store_expanded`.  
- The publication attempt at step 4 failed because the required `store_expanded` was not produced.  

**Action Required for Future Tasks:**  
Execute `expand_store` before publishing to fulfill the deliverable.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment Dependency

**Established Rule:**  
To fulfill a work order requiring `dictionary_attached`, the `load_dictionary` tool **must** be executed before publication. The trajectory demonstrates that attempting to publish without this output results in rejection (observed in step 4 of R19).

**Applicability:**  
- **Required Output:** The target deliverable explicitly demands `dictionary_attached` (from the work order's `required_output` field).  
- **Missing Prerequisite:** In trajectory R19, the `load_dictionary` tool was never called, and the `dictionary_attached` output was absent when publication was attempted. This directly caused the failed submission.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Expanding groups (`expand_store`, `expand_account`, etc.) or inspecting the worksheet alone does not satisfy the requirement for `dictionary_attached`. The evidence in R19 confirms that these steps are insufficient.  
- **Untested:** Whether `load_dictionary` requires prior operations (e.g., `index_accounts` or `map_lines`) to function correctly. The trajectory does not test this dependency.  

**Alternative Explanations Preserved:**  
- The failure in R19 could theoretically stem from an untested interaction between `load_dictionary` and other unexecuted tools (e.g., `index_accounts`). However, the evidence definitively rules out publication without `dictionary_attached`.  

**Trajectory Reference:**  
- R19: Publication failed due to absence of `dictionary_attached` despite expansions and inspections.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill

**Rule:**  
If the deliverable requires `source_rows`, avoid applying `map_lines`, as it replaces `source_rows` with `mapped_rows`, rendering the required output unavailable. Instead, after expanding the store (`expand_store`) to generate `source_rows`, proceed directly to `publish`.

**Observations:**  
- In trajectory **R20**, `source_rows` were generated via `expand_store` (step 3) and were available before `map_lines` was applied (step 4).  
- Applying `map_lines` replaced `source_rows` with `mapped_rows`, which may have invalidated the deliverable’s requirement for `source_rows`.  
- The final `publish` attempt failed, suggesting the required output (`source_rows`) was no longer present when publication was triggered.  

**Untested Possibility vs. Evidence-Ruled-Out Case:**  
- **Untested:** Whether `aggregate` or `load_dictionary` affects the availability of `source_rows` (not observed in this case).  
- **Evidence-Ruled-Out:** Using `map_lines` when `source_rows` are explicitly required, as it destroys the required output.  

**Alternative Explanations:**  
- The work order’s `required_output` may have been misconfigured (e.g., intended to require `mapped_rows` instead of `source_rows`). However, this trajectory’s failure aligns with the assumption that `source_rows` must remain intact for publication.  

**Applicability:**  
This rule applies when the deliverable explicitly requires `source_rows` and no downstream processing (e.g., mapping or aggregation) is mandated.
</trajectory_skill>