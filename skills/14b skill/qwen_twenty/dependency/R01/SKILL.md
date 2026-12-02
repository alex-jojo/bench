<trajectory_skill id="R01">


### Provisional Skill: Expand Period for Period Handoff

**Supported Rule**:  
When the required deliverable is `period_expanded` (as in *R01*), the `expand_period` tool directly produces the needed output without requiring prior mapping, indexing, or aggregation. This action alone satisfies the task, as confirmed by the accepted publication in the trajectory.

**Applicability**:  
- **Observations**: In *R01*, `expand_period` was applied immediately, generating `period_expanded` and enabling publication. No other operations (e.g., `map_lines`, `aggregate`) were needed for this specific deliverable.  
- **Resource Context**: The initial state included `base_worksheet` but no `period_expanded`, making `expand_period` the minimal required step.  

**Unresolved Cases**:  
- **Untested Possibilities**: If the worksheet required additional transformations (e.g., `mapped_rows` or `store_totals`), `expand_period` might not suffice. This case does not rule out such scenarios.  
- **Alternative Explanations**: The success here could depend on the absence of nested groups or prerequisites (e.g., no need to first expand `store` or `account` groups).  

**Evidence**:  
- *R01* confirms `expand_period` achieves `period_expanded` directly.  
- The trajectory’s `publish` step succeeded after `expand_period`, validating the output met the deliverable.  

**Limitation**:  
A single example cannot establish a universal rule. Other tasks might require chaining operations (e.g., `expand_store` → `aggregate`). This skill applies only to cases where `period_expanded` is the sole required output.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Store Expansion for Key Materialization

**Supported Rule**:  
To materialize the store key (`store_expanded`) as required by the work order, apply the `expand_store` tool. Observations from trajectory **R02** confirm that calling `expand_store` produces the required output, enabling successful publication. The task succeeded after expanding the store group, with no further processing needed.

**Applicability**:  
This rule applies when the deliverable explicitly requires `store_expanded` and the starting stock lacks it. The trajectory demonstrates that direct expansion of the store group fulfills the requirement without unnecessary steps.

**Unresolved Cases**:  
- **Untested Possibility**: Whether other expansions (e.g., `expand_period`) are ever required for store key materialization. The evidence here does not rule out such dependencies in different configurations.  
- **Alternative Explanation**: The `expand_period` step in trajectory R02 may have been redundant or part of a broader workflow, but its necessity for this specific task remains unproven. The task succeeded without it, suggesting it is not strictly required here.

**Cited Trajectory**:  
- **R02**: `expand_store` produced `store_expanded`, which was sufficient for publication. The `expand_period` step did not affect the outcome but was not disallowed by the system.  

**Note**: A single trajectory cannot confirm universal dependencies. Further testing is needed to determine if `expand_period` or other steps are ever necessary for this goal.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Account Expansion for Materialization

**Supported Rule:**  
When the required output is `account_expanded` (as in work order *ledger-r01-training-03*), expanding the account group via `expand_account` is a valid step to materialize original source account codes. This action directly produces the target output, as observed in trajectory **R03** (steps 3 and 4).

**Applicability:**  
- **Confirmed:** The trajectory shows that `expand_account` successfully generates `account_expanded` when no prior expansion of the same group exists.  
- **Dependencies:** No conflicting operations (e.g., prior `expand_account` calls) were present in the initial state, allowing this step to proceed without voiding the candidate.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether other expansions (e.g., `expand_period` or `expand_store`) are redundant or required in similar workflows. The trajectory includes them but does not confirm their necessity for the target output.  
- **Ruled Out:** The need for `index_accounts` or `load_dictionary` in this specific case, as they were not required to achieve the deliverable.  

**Limitations:**  
A single trajectory cannot confirm that `expand_account` is universally required for `account_expanded` or that other steps are unnecessary. Alternative workflows (e.g., reordering expansions) remain plausible but untested here.  

**Cited Evidence:**  
- Trajectory **R03** (steps 3–4): `expand_account` produced `account_expanded`, enabling successful publication.  
- Initial state: `account_expanded` was missing, confirming its derivation from the expansion step.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule:**  
To satisfy a work order requiring the `dictionary_attached` output, the `load_dictionary` tool must be executed **before** publication. This is confirmed by trajectory **R04**, where `load_dictionary` (step 2) produced `dictionary_attached`, enabling successful publication (step 4). The intermediate inspection (step 3) validated the availability of `dictionary_attached` post-load.

**Applicability:**  
This rule applies when the target deliverable explicitly requires the account dictionary to be attached, and the starting_stock does not already include `dictionary_attached`. The trajectory demonstrates that no prior expansions (e.g., `expand_account`, `expand_store`) or processing steps (e.g., `index_accounts`, `map_lines`) are required for this specific task.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** Tools like `index_accounts` (produces `account_index`) or expansions (`expand_account`, etc.) do not attach dictionaries. The trajectory confirms these are irrelevant here.  
- **Untested:** Whether alternative dictionary sources (e.g., external files) could bypass `load_dictionary` is not addressed. However, the public interface specifies `load_dictionary` as the only method for attaching dictionaries, per its tool description.

**Unresolved Cases:**  
A single trajectory cannot confirm if `load_dictionary` is universally required for all dictionary-related tasks. For example, if a work order required a different dictionary type (not specified here), alternative workflows might exist. However, within the given context, `load_dictionary` is the only valid method.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill:  
**When the required output is `mapped_rows` and `account_index` is present, loading the dictionary, expanding the account group, and applying `map_lines` suffices to complete the deliverable.**

#### Observations from Trajectory R05:  
- **Established Conditions**:  
  - The `account_index` was in `starting_stock`, and `source_rows` became available after `expand_account` was applied.  
  - `map_lines` directly produced the required `mapped_rows` output, which triggered a successful publication.  
  - No aggregation or period expansion was needed, as the task required only reporting-line assignment, not grouping or time-based processing.  

- **Untested Possibilities**:  
  - Whether `expand_period` or `aggregate` could be omitted in other cases where `mapped_rows` is the target (e.g., if `source_rows` were already expanded via a different method).  
  - Whether `load_dictionary` is strictly required if the account dictionary is already attached to the workbook.  

- **Evidence-Ruled-Out Cases**:  
  - Applying `aggregate` or `expand_period` before `map_lines` was unnecessary here, as the task did not require period-based grouping or store-level totals.  
  - Reusing `source_rows` without first expanding the account group would fail (as `source_rows` were not in `starting_stock` initially).  

#### Notes:  
This rule applies to tasks where `mapped_rows` is the sole deliverable and `account_index` is preloaded. Alternative paths (e.g., using `load_dictionary` after `expand_account`) remain untested but are not excluded by this evidence.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Index, Load, Map, Publish for Reporting-Line Detail**

#### Supported Rule:
When the deliverable requires **mapped_rows** (e.g., "Reporting-line detail"), the necessary steps are:  
1. **Index accounts** (`index_accounts`) to link source accounts to supplier records.  
2. **Load the dictionary** (`load_dictionary`) to attach the account dictionary to the workbook.  
3. **Map lines** (`map_lines`) to assign reporting lines to source postings.  
4. **Publish** (`publish`) once `mapped_rows` is available.  

This sequence was confirmed in trajectory **R06**, where these steps completed the task in 4 calls (optimal) with no voided operations.  

---

#### Applicability:  
- **Required Output**: `mapped_rows` (not `store_totals` or other outputs).  
- **Initial State**: Starting stock includes `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  
- **Dependencies**:  
  - `index_accounts` and `load_dictionary` must precede `map_lines` (as observed in R06).  
  - No expansions (`expand_account`, `expand_period`, `expand_store`) were needed, as they were already in starting stock.  

---

#### Unresolved Cases:  
- **Alternative Orders**: Could `load_dictionary` precede `index_accounts`? Not ruled out here (trajectory R06 does not test this).  
- **Unnecessary Steps**: If `aggregate` were required for `store_totals`, it would need to follow `map_lines` (but this case did not require it).  
- **Missing Prerequisites**: If starting stock lacked expanded groups, expansions would be mandatory before mapping.  

---

#### Key Observations from R06:  
- `index_accounts` and `load_dictionary` created prerequisites for `map_lines`.  
- Publication succeeded only after `mapped_rows` was produced.  
- No work units were exhausted, ensuring all steps completed.  

This skill applies to tasks with identical starting stock and deliverables but does not generalize to cases requiring aggregation or different initial states.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill:  
**When the required output is `store_totals` and `dictionary_attached` is missing from the starting stock, load the dictionary first, then map lines, and aggregate to complete the deliverable.**

#### Observations:  
- In trajectory **R07**, `dictionary_attached` was absent in the initial `starting_stock`, necessitating a call to `load_dictionary` before `map_lines` and `aggregate` could proceed.  
- The sequence `load_dictionary → map_lines → aggregate → publish` successfully achieved the target `store_totals` with optimal call efficiency.  
- The work order’s success relied on completing all required outputs (`dictionary_attached`, `mapped_rows`, `store_totals`) before publication.  

#### Distinguished Possibilities:  
- **Ruled out**: The assumption that `map_lines` can proceed without `dictionary_attached` is invalid here, as the trajectory explicitly required `load_dictionary` first.  
- **Untested**: Whether `dictionary_attached` is always required for `map_lines` or if it can be bypassed in cases where `account_index` is already present (as in this trajectory’s `starting_stock`).  

#### Notes:  
- A single trajectory cannot confirm if `dictionary_attached` is universally required or if alternative paths (e.g., skipping `load_dictionary` if `account_index` is sufficient) exist.  
- Future tasks should inspect `available_outputs` to confirm prerequisites before applying irreversible operations like `load_dictionary`.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expanding Period, Store, and Account Groups for Source Rows

**Supported Rule:**  
When the required deliverable is `source_rows`, expanding the **period**, **store**, and **account** groups (via `expand_period`, `expand_store`, and `expand_account`) is sufficient to make `source_rows` available for publication. This was confirmed in trajectory **R08**, where these three expansions were performed sequentially, leading to the availability of `source_rows` and successful publication.

**Applicability:**  
This rule applies to work orders where `source_rows` is the required output and the worksheet initially lacks expanded groups for period, store, and account. The trajectory shows that these expansions are necessary to unlock `source_rows` in this context.

**Unresolved Cases:**  
- **Untested Possibilities:**  
  - Whether a subset of these expansions (e.g., only `expand_account` and `expand_store`) could suffice if `source_rows` depends on fewer grouping keys.  
  - Whether alternative prerequisites (e.g., `load_dictionary` or `index_accounts`) might be required in other cases where these outputs are missing.  

- **Evidence-Ruled-Out Possibilities:**  
  - The need for `map_lines` or `aggregate` in this specific case, as their outputs (`mapped_rows`, `store_totals`) were not required for the deliverable `source_rows`.  

**Preserved Alternatives:**  
- Other work orders may require different sequences or combinations of expansions (e.g., if `source_rows` depends on additional grouping keys).  
- The order of expansions (e.g., `expand_account` first) might not be critical, though the trajectory used a specific sequence.  

**Cited Trajectory:**  
- **R08** established that expanding period, store, and account groups enables `source_rows` when they are initially missing.  

This skill avoids overgeneralization by acknowledging that a single example cannot define universal rules.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Account Index Handoff Workflow

**Supported Rule:**  
To deliver the `account_index` output, **expanding the account group** (`expand_account`) is a prerequisite for **indexing accounts** (`index_accounts`). This sequence ensures the necessary source data is accessible before building the batch index.

**Applicability:**  
- **Observations Establish:** In trajectory R09, `expand_account` was required to generate `account_expanded`, which was a prerequisite for `index_accounts` to produce `account_index`. The successful publication confirms this dependency.  
- **Untested Possibility:** Whether alternative expansions (e.g., `expand_store` or `expand_period`) could also unlock the required data for `index_accounts` (unlikely, given the task's focus on account codes).  
- **Evidence Rules Out:** The need for `map_lines` or `aggregate` in this specific case, as the deliverable (`account_index`) does not depend on mapping or aggregation.  

**Unresolved Cases:**  
- Whether `expand_account` is universally required for `index_accounts` across all work orders (this instance only confirms it for account-indexing tasks).  
- If `account_expanded` could be bypassed via other means (e.g., preloaded data).  

**Trajectory Reference:**  
- R09: `expand_account` → `index_accounts` → `publish` (successful).  
- Initial missing outputs: `account_expanded` (resolved by `expand_account`).  

**Alternative Explanations:**  
- If the supplier’s batch already included `account_expanded`, `expand_account` might be skipped. However, this instance’s initial state lacked it.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Mapping Line Assignment for Reporting

**Supported Rules**  
When the deliverable requires `mapped_rows` (assigning reporting lines to source accounts), the following sequence is effective:  
1. **Expand store groups** (`expand_store`) to access nested store data.  
2. **Attach the account dictionary** (`load_dictionary`) to link accounts to supplier records.  
3. **Expand account groups** (`expand_account`) to expose source rows.  
4. **Map lines** (`map_lines`) to assign reporting lines, producing `mapped_rows`.  
5. **Publish** once `mapped_rows` is available.  

**Applicability**  
This applies when `account_index` and `period_expanded` are already present (as in trajectory R10). Reusing existing outputs minimizes calls.  

**Unresolved Cases**  
- **Untested possibilities**: Could `expand_period` or `aggregate` ever be required for `mapped_rows`? Not ruled out here.  
- **Alternative paths**: Could `map_lines` bypass `expand_account` if `source_rows` are already exposed? Not confirmed by this trajectory.  

**Evidence from R10**  
- `expand_store`, `load_dictionary`, and `expand_account` unlocked prerequisites for `map_lines`.  
- No need for `aggregate` or `expand_period` in this case.  
- Publication succeeded after producing `mapped_rows` with 5 optimal calls.  

**Note**  
This skill is context-specific to `mapped_rows` deliverables and assumes starting stock includes `account_index` and `period_expanded`. Other configurations may require different steps.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Store Expansion Dependencies

**Supported Rule**:  
Expanding a store group (`expand_store`) may require prior expansion of account or period groups, as attempting `expand_store` after `index_accounts` and `load_dictionary` (but without prior account/period expansion) resulted in a voided candidate (trajectory R11). This suggests that `expand_store` depends on unmet prerequisites related to account or period group structure.

**Applicability**:  
- **Observations**: In R11, `expand_store` failed after `index_accounts` and `load_dictionary`, indicating that these steps alone are insufficient. The required output `store_expanded` was not achieved, and the order was scrapped.  
- **Evidence Rules Out**: The possibility that `expand_store` can be applied directly after `index_accounts` and `load_dictionary` without prior account/period expansion.  
- **Untested Possibility**: Whether `expand_account` or `expand_period` must be completed before `expand_store` (e.g., to resolve group hierarchies).  

**Unresolved Cases**:  
- No evidence confirms whether `expand_account` or `expand_period` would resolve the dependency.  
- Alternative explanations (e.g., missing data in `base_worksheet`, incorrect dictionary mapping) remain plausible but untested.  

**Action Guidance**:  
If `expand_store` fails, check if `expand_account` or `expand_period` are required prerequisites. Reorder operations to address group expansions before attempting `expand_store`.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Prerequisites

**Rule:**  
To successfully attach the account dictionary (`dictionary_attached`), the `index_accounts` operation must be completed before invoking `load_dictionary`. This ensures the batch index linking source accounts to supplier records is established as a prerequisite.

**Applicability:**  
- Observed in trajectory **R12**: The attempt to call `load_dictionary` (Step 4) resulted in an irreversible failure (`candidate_void`). At that point, the `account_index` output was not present in `available_outputs`, indicating the prerequisite `index_accounts` had not been executed.  
- The `index_accounts` tool was not used in this trajectory, leaving the dictionary attachment incomplete.

**Unresolved Cases:**  
- No evidence confirms whether `load_dictionary` could succeed if `index_accounts` were executed first. This remains untested in the provided trajectory.  
- Alternative explanations (e.g., `load_dictionary` might not require `index_accounts`) are not ruled out by this data alone, as the failure could stem from other unobserved factors (e.g., missing supplier data).

**Key Observations:**  
- `load_dictionary` failed when called without `account_index` in the worksheet.  
- The required output `dictionary_attached` was never achieved in this episode.  
- The trajectory ended with `work_order_ended: true` and `task_success: false`, confirming the failure to meet the deliverable.  

**Actionable Insight:**  
Future tasks requiring `dictionary_attached` should prioritize executing `index_accounts` before `load_dictionary` to avoid voiding the candidate.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Account Expansion Prerequisites

**Supported Rule:**  
Expanding an account group (`expand_account`) requires prior completion of the account index (`account_index`) and attachment of the account dictionary (`dictionary_attached`). These prerequisites ensure the account codes are materialized correctly before expansion.

**Applicability:**  
- Observed in trajectory **R13**: The attempt to call `expand_account` failed (voided the candidate) after only `expand_period` was completed. The `account_index` (a starting stock item) was present, but the `dictionary_attached` output was missing. This suggests the dictionary was not loaded, violating the implicit dependency for `expand_account`.  
- The required output `account_expanded` could not be achieved because the prerequisite steps (e.g., `load_dictionary`) were not executed before `expand_account`.

**Unresolved Cases:**  
- It is unclear whether `account_index` alone suffices for `expand_account` or if `dictionary_attached` is strictly required. The evidence rules out skipping these steps but does not confirm their exact order.  
- Alternative explanations (e.g., `expand_account` might work without `dictionary_attached` if `account_index` is sufficient) remain possible but untested in this trajectory.

**Actionable Insight:**  
To achieve `account_expanded`, prioritize loading the dictionary (`load_dictionary`) and verifying the account index (`account_index`) before invoking `expand_account`. This aligns with the observed failure in R13 and avoids voiding the candidate.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Prerequisite Validation for Indexing

**Observations:**  
In trajectory R14, applying `index_accounts` immediately after `expand_period` caused irreversible failure. The system voided the candidate, indicating that `index_accounts` requires unmet prerequisites (e.g., `account_expanded` or `dictionary_attached`). The available outputs at step 4 were limited to `account_index`, `base_worksheet`, and `period_expanded`, suggesting that `index_accounts` was executed prematurely.

**Supported Rules:**  
- **Prerequisite Dependency:** `index_accounts` must be applied **after** `expand_account` and `load_dictionary` to ensure the account dictionary and expanded account structure are available.  
- **Single-Use Processing:** Attempting `index_accounts` when its prerequisites are unmet voids the candidate, as seen in step 4 of R14.  

**Untested Possibility:**  
Whether `index_accounts` could succeed if `expand_account` and `load_dictionary` were executed **before** `index_accounts` (not tested in this trajectory).  

**Unresolved Cases:**  
- The exact sequence of `expand_account`, `load_dictionary`, and `index_accounts` is not confirmed.  
- Whether `period_expanded` is a prerequisite for `index_accounts` remains unproven.  

**Applicability:**  
This rule applies to tasks requiring account indexing, where missing prerequisites (e.g., dictionary or expanded accounts) void the candidate. Alternative explanations (e.g., `period_expanded` being sufficient) remain plausible but untested.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Ensure `source_rows` are available before invoking `map_lines`**

#### Observations:
- In trajectory **R15**, the agent attempted to call `map_lines` without having `source_rows` in the worksheet. This triggered a **candidate_void** and ended the order.
- The initial `available_outputs` included `base_worksheet` but **not** `source_rows`, indicating `source_rows` were either missing or not yet exposed.
- The failure confirms that **`map_lines` requires `source_rows` as a prerequisite**, and their absence invalidates the operation.

#### Applicability:
- **Rule**: `map_lines` **must** be preceded by steps that expose or generate `source_rows` (e.g., expanding groups or processing the base worksheet to reveal them).
- **Unresolved Case**: Whether `source_rows` can be generated by expanding `account`, `store`, or `period` groups (not tested in R15). The trajectory does not confirm or deny this possibility.

#### Key Constraints:
- A single failure (R15) **does not** establish that `source_rows` are never generated by expansions. Alternative explanations (e.g., `source_rows` being part of `base_worksheet` but not accessible until a specific expansion) remain plausible.
- The evidence **rules out** using `map_lines` without `source_rows` but does **not** confirm how `source_rows` are obtained.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Dictionary Attachment Prerequisite for Mapping

**Supported Rule**:  
The `load_dictionary` tool must be executed **before** `map_lines` to avoid voiding the candidate. Observations from trajectory **R16** show that attempting `map_lines` without first attaching the account dictionary (via `load_dictionary`) resulted in irreversible failure (`candidate_void`). This establishes that the dictionary is a prerequisite for mapping lines.

**Applicability**:  
This rule applies when the worksheet lacks the `dictionary_attached` output. The failure in R16 occurred after `index_accounts` (which produced `account_index`) but before `load_dictionary`, confirming that the dictionary is required for `map_lines` to succeed.

**Untested Possibilities**:  
- Whether `map_lines` could succeed if the dictionary was attached **after** mapping (though this is unlikely given the irreversible failure).  
- Whether alternative tools (e.g., `expand_account` or `index_accounts`) could implicitly provide dictionary data without `load_dictionary`.  

**Evidence-Ruled-Out Cases**:  
- The possibility of executing `map_lines` without `dictionary_attached` is invalidated by the failure in R16.  
- The assumption that `account_index` alone suffices for mapping is disproven by the same failure.  

**Alternative Explanations**:  
While the failure could theoretically stem from missing `source_rows` or insufficient work units, the trajectory confirms `source_rows` were present and work units were available (6 remaining after step 2). Thus, the dictionary dependency is the most plausible cause.  

**Trajectory Reference**:  
- **R16**: `map_lines` failed after `index_accounts` but before `load_dictionary`, with `dictionary_attached` absent.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Prerequisite Validation for Aggregation**

**Observations Established:**  
- The `aggregate` tool requires `mapped_rows` as a prerequisite (attempting `aggregate` without it voids the candidate).  
- `mapped_rows` is produced by `map_lines`, which depends on `source_rows` (available in starting_stock) and likely `account_index` (produced by `index_accounts`, though not explicitly used here).  
- The trajectory failed because `aggregate` was applied prematurely, before `mapped_rows` existed.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Ruled Out:** Aggregation cannot proceed without `mapped_rows` (evidenced by the voided candidate in step 4).  
- **Untested Possibility:** Whether `map_lines` could have been applied earlier (e.g., after `load_dictionary` but before `aggregate`) to generate `mapped_rows` and satisfy the prerequisite.  

**Applicability & Alternatives:**  
- Always validate that `mapped_rows` exists before calling `aggregate`.  
- Alternative paths may involve `index_accounts` or expansions (`expand_account`, `expand_store`) to prepare data for `map_lines`, but these were not tested here.  
- Trajectory **R17** confirms that missing prerequisites (e.g., `mapped_rows`) invalidate `aggregate`, but does not confirm whether `map_lines` alone suffices to generate `mapped_rows`.  

**Unresolved Cases:**  
- Whether `load_dictionary` or `index_accounts` are required before `map_lines` (not tested here).  
- If other expansions (e.g., `expand_period`) are necessary for `map_lines` (not confirmed).  

**Cited Evidence:**  
- Step 4: `aggregate` voided due to missing `mapped_rows` (terminal outcome).  
- Initial missing outputs included `mapped_rows` (required for deliverable).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Account Expansion Dependency

**Observations:**
- The required deliverable `account_expanded` was never produced in trajectory **R18**.
- Expanding period (`expand_period`) and store (`expand_store`) groups did not fulfill the target of materializing source account codes.
- Publication failed despite completing 2 of 3 required outputs (`period_expanded`, `store_expanded`), confirming that **only `account_expanded` satisfies the handoff target**.

**Applicable Rules:**
- **Expand_account is required** to meet the deliverable. Expanding other groups (period/store) does not substitute for this.
- **Publication depends on required_output** being fully satisfied. Partial completion (2/3 outputs) is insufficient.

**Unresolved Cases:**
- Whether `expand_account` would succeed if called (not tested in R18).
- Whether alternative sequences (e.g., `expand_account` first) could reduce calls while meeting requirements.

**Evidence-Ruled-Out Possibilities:**
- Expanding period/store groups alone can fulfill the account handoff target (disproven by R18's failed publication).
- Publication can proceed without `account_expanded` (disproven by R18's terminal outcome).

**Alternative Explanations:**
- The supplier's batch might already contain `account_expanded` (but this was not in starting_stock).
- The `account_index` and `dictionary_attached` might indirectly enable account expansion (but this was not validated in R18).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment Dependency

**Supported Rule:**  
To fulfill a task requiring `dictionary_attached`, the `load_dictionary` tool must be invoked **before** publication. This is confirmed by the trajectory where `expand_account` (producing `account_expanded` and `source_rows`) was performed but `load_dictionary` was omitted, leading to a rejected publication. The required output `dictionary_attached` was never generated.

**Applicability:**  
- **Required for success:** If the target deliverable explicitly demands `dictionary_attached`, `load_dictionary` must be called.  
- **Prerequisite check:** `load_dictionary` requires no prior outputs (per tool description), so it can be executed early in the workflow.  

**Unresolved Cases:**  
- The trajectory does not test whether `load_dictionary` is required if the task target does **not** explicitly name `dictionary_attached`.  
- Alternative paths (e.g., using `inspect` to confirm `dictionary_attached` exists before publication) remain untested.  

**Evidence from Trajectory R19:**  
- `expand_account` was applied successfully (observed outputs: `account_expanded`, `source_rows`).  
- `load_dictionary` was never called, so `dictionary_attached` was missing when `publish` was attempted.  
- The system rejected publication because the required output (`dictionary_attached`) was not present.  

**Conclusion:**  
In tasks requiring `dictionary_attached`, `load_dictionary` is a mandatory step. This example does not rule out scenarios where `dictionary_attached` might already exist in the starting stock, but it confirms that omitting `load_dictionary` when needed will fail publication.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Expand Account to Unlock Source Rows, Avoid Unnecessary Mapping

**Supported Rules & Observations**  
- **Expand_account** is required to generate **source_rows** (observed in step 3: `available_outputs` included `source_rows` after expanding the account).  
- **Map_lines** and **aggregate** replace or supersede intermediate outputs:  
  - `map_lines` replaces `source_rows` with `mapped_rows` (observed in step 4: `source_rows` vanished from `available_outputs`).  
  - `aggregate` produces `store_totals` but does not restore `source_rows`.  
- **Publication fails** if the worksheet lacks the required deliverable (`source_rows`), even if other outputs (e.g., `store_totals`) are present (trajectory R20: publication rejected despite `store_totals` being available).  

**Applicability**  
- When the deliverable explicitly requires **source_rows**, prioritize `expand_account` and **avoid** `map_lines` or `aggregate` unless the deliverable explicitly demands `mapped_rows` or `store_totals`.  
- **Untested possibility**: Could `source_rows` be preserved alongside `mapped_rows`? (Not ruled out by evidence; requires testing.)  
- **Ruled-out possibility**: `source_rows` cannot be regenerated after `map_lines` is applied (trajectory R20 shows `source_rows` disappears post-mapping).  

**Unresolved Cases**  
- What if the deliverable requires both `source_rows` and `mapped_rows`? (No evidence addresses this scenario.)  
- Does `expand_account` depend on `account_index`? (Assumed valid here, but untested.)  

**Cited Trajectory**  
- R20: `expand_account` (step 3) unlocked `source_rows`, but subsequent `map_lines` (step 4) removed them, leading to failed publication.
</trajectory_skill>