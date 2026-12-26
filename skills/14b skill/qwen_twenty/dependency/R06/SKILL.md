<trajectory_skill id="R01">


### Provisional Skill: Account Expansion for Handoff

**Supported Rule**:  
When the required deliverable is `account_expanded` (as in work order *ledger-r06-training-01*), **expanding the account group** (`expand_account`) is necessary if the output is missing. Once `account_expanded` is available, **publication** (`publish`) completes the order.  

**Applicability**:  
- The trajectory confirms that `expand_account` produces the required output (`account_expanded`), enabling publication.  
- Inspection (`inspect`) is unnecessary if the required output is known to be missing (as in the initial state of *R01*), though the example included it.  

**Unresolved Cases**:  
- The trajectory used 4 calls (inspect → expand → inspect → publish) but the minimum was 2. This suggests **inspections can be skipped** if the required output is explicitly known to be missing, but this remains untested.  
- The evidence does **not rule out** scenarios where intermediate inspections are required to confirm prerequisites (e.g., if `account_expanded` depended on other outputs).  

**Observations from R01**:  
- `expand_account` successfully produced `account_expanded` (step 2).  
- Publication was accepted after `account_expanded` was available (step 4).  
- Extra inspections did not prevent success but increased call count.  

**Untested Possibility**:  
- Directly applying `expand_account` without prior inspection (if the required output is known to be missing) may reduce calls.  

**Evidence-Ruled-Out Possibility**:  
- The trajectory does not support the claim that `inspect` is required to identify missing outputs (since the initial state already listed `account_expanded` as missing).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Period Expansion for Required Output

**Supported Rule:**  
When the required output is `period_expanded`, applying the `expand_period` tool directly achieves the goal. This is evidenced by trajectory **R02**, where after expanding the period group (step 3), the required output `period_expanded` became available, enabling successful publication (step 4).

**Applicability:**  
This rule applies when the target deliverable explicitly requires materializing the period key (`period_expanded`). The trajectory confirms that no prior steps (e.g., `expand_account`) are strictly necessary for this specific output, though they may be part of broader workflows.

**Unresolved Cases:**  
- **Untested Possibilities:** Whether `expand_account` or other expansions are prerequisites for `expand_period` in different contexts (e.g., if the worksheet structure depends on nested groups).  
- **Evidence-Ruled-Out Cases:** The trajectory does not support the claim that `expand_account` is required for `period_expanded` in this instance, as the task succeeded without it.  

**Alternative Explanations Preserved:**  
While `expand_account` was executed in R02, its necessity for the specific goal of `period_expanded` remains unproven. The evidence does not exclude scenarios where additional expansions might be required for complex worksheet structures.  

**Cited Trajectory:**  
- **R02:** `expand_period` (step 3) produced `period_expanded`, which was confirmed as the required output for successful publication.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Expand Store Group for Store Key Materialization

**Supported Rule**:  
To materialize the store key (i.e., produce `store_expanded`), the `expand_store` operation must be performed. This is confirmed by trajectory **R03**, where after executing `expand_store` (step 3), the `store_expanded` output became available in `available_outputs`, enabling successful publication (step 4). The terminal outcome (`task_success: true`) validates that this step fulfilled the work order's target of "hand off the worksheet with the store key materialized."

**Applicability**:  
This rule applies when the deliverable explicitly requires `store_expanded` and the worksheet lacks it initially. The trajectory demonstrates that no other operations (e.g., `expand_account`, `expand_period`) are strictly necessary for this outcome, though they may be performed without penalty.

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_store` alone suffice without prior expansions? The trajectory does not test this, as `expand_account` and `expand_period` were executed first. Alternative paths (e.g., skipping these expansions) remain unvalidated.  
- **Evidence-Ruled-Out Cases**: No evidence contradicts the necessity of `expand_store` for `store_expanded`. Other operations (e.g., `aggregate`, `map_lines`) are unrelated to the store key materialization and were not required here.  

**Citations**:  
- Trajectory R03: After `expand_store`, `store_expanded` appeared in `available_outputs` (step 3 observation).  
- Terminal outcome: `correct_submission: true` and `new_required_outputs_completed: 3` (including `store_expanded`).  

**Note**: A single example cannot establish universal rules. Other scenarios might require additional steps (e.g., if `expand_store` depends on prior expansions). Always inspect prerequisites explicitly.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Account Index Handoff

**Supported Rule:**  
When the deliverable requires the `account_index` output, **invoke `index_accounts`** after confirming the account dictionary is attached (via `load_dictionary` or `starting_stock`). This directly produces the required `account_index`, enabling publication without additional steps.

**Applicability:**  
- **Trajectory ID:** R04  
- **Observations:**  
  - `index_accounts` successfully generated `account_index` (required output) in Step 2.  
  - `dictionary_attached` was present in `starting_stock`, satisfying prerequisites.  
  - No expansions (`expand_account`, `expand_period`, etc.) or mapping (`map_lines`) were needed, as they are irrelevant to index generation.  

**Untested Possibility:**  
Whether `load_dictionary` must be explicitly called if `dictionary_attached` is not in `starting_stock` (e.g., if the dictionary is missing initially). This case is not ruled out by the evidence but also not tested here.  

**Unresolved Cases:**  
- Scenarios where the account dictionary is missing and requires `load_dictionary` before `index_accounts`.  
- Whether `inspect` steps are strictly necessary or optional for verifying prerequisites.  

**Alternative Explanations Preserved:**  
The trajectory did not test dependencies between `dictionary_attached` and `index_accounts` beyond confirming their coexistence. Other workflows might require `load_dictionary` explicitly if the dictionary is not pre-attached.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Index Accounts, Expand Store, Map Lines for Reporting-Line Detail**

**Supported Rules:**  
- To deliver `mapped_rows` (required output), **`index_accounts`** must be performed first to link source accounts to supplier records.  
- **`expand_store`** is necessary to expose `source_rows`, a prerequisite for **`map_lines`** (which produces `mapped_rows`).  
- **`map_lines`** must follow these steps to assign reporting lines to postings.  

**Applicability:**  
- This sequence applies when the worksheet lacks `source_rows` (as in trajectory R05, where `expand_store` was required to unlock them).  
- **`index_accounts`** and **`expand_store`** are critical here, but other expansions (e.g., `expand_account`) may be redundant if their outputs are already in `starting_stock`.  

**Unresolved Cases:**  
- Whether **`index_accounts`** is always required if `account_index` is not in `starting_stock` (trajectory R05 confirms it is).  
- If alternative paths (e.g., reusing existing `source_rows` without `expand_store`) could achieve the same result in other scenarios.  

**Evidence from R05:**  
- **`index_accounts`** → unlocked `account_index` (needed for mapping).  
- **`expand_store`** → exposed `source_rows`, enabling **`map_lines`**.  
- **`map_lines`** → produced `mapped_rows`, satisfying the deliverable.  

**Untested Possibilities:**  
- Could **`map_lines`** succeed without **`index_accounts`** if `account_index` is already present?  
- Might **`expand_period`** or **`expand_account`** ever be required for this task?  

**Note:** A single trajectory cannot confirm universal rules (e.g., "always expand store first"). Alternative explanations (e.g., different expansion orders) remain plausible.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Account Mapping Workflow**

**Supported Rules**  
- To produce `mapped_rows` (required for publication), the sequence **load_dictionary → index_accounts → map_lines** is necessary.  
  - *Observations from R06*: `load_dictionary` attaches the account dictionary, enabling `index_accounts` to link source accounts to supplier keys, which `map_lines` uses to assign reporting lines.  
  - *Applicability*: This sequence is required when the worksheet lacks `account_index` and `mapped_rows` initially, as in R06.  

**Untested Possibilities**  
- **Alternative pathways**: Could `expand_account` or `expand_store` precede `load_dictionary`? Unconfirmed—R06 did not test this.  
- **Redundancy**: Is `index_accounts` always needed after `load_dictionary`? R06 assumes yes, but no evidence rules out skipping it if `account_index` already exists.  

**Evidence-Ruled-Out Cases**  
- **Skipping steps**: Attempting `map_lines` without `account_index` (produced by `index_accounts`) would fail, as seen in R06’s initial missing outputs.  
- **Reordering**: Applying `publish` before `map_lines` would fail, as `mapped_rows` is explicitly required for delivery.  

**Reservations**  
- This skill applies only to work orders requiring `mapped_rows` with no pre-existing `account_index`. Other configurations (e.g., preloaded dictionaries) may bypass steps.  
- Trajectory R06 does not test whether `load_dictionary` is strictly necessary if `account_index` already exists.  

**Cited Evidence**  
- Trajectory R06: Steps 1–4 confirm the sequence `load_dictionary` → `index_accounts` → `map_lines` → `publish` succeeds with no voided candidates.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Store Close Schedule Processing

**Supported Rule**:  
When the deliverable requires `store_totals` and the starting_stock lacks `account_index` and `mapped_rows`, the sequence **index_accounts → map_lines → aggregate → publish** is a valid path to completion. This was confirmed in trajectory **R07**, where these steps produced the required output with optimal call efficiency (4/4 steps).

**Applicability**:  
- **Prerequisites**: Starting_stock must include `source_rows`, `account_expanded`, `period_expanded`, `store_expanded`, and `dictionary_attached` (as in R07).  
- **Unresolved Cases**: Whether alternative sequences (e.g., reordering expansions or using `inspect` earlier) could achieve the same result with fewer work units.  

**Evidence-Driven Exclusions**:  
- **Ruled Out**: The need for `expand_account`, `expand_period`, or `expand_store` in this case, as their outputs were already in starting_stock.  
- **Untested Possibility**: Whether `load_dictionary` or `inspect` could be omitted if `dictionary_attached` is guaranteed by the supplier.  

**Alternative Explanations**:  
- If `account_index` or `mapped_rows` were pre-existing, skipping `index_accounts` or `map_lines` might be valid. However, this case does not test such scenarios.  

**Trajectory Reference**:  
- **R07** confirmed the sequence, with `aggregate` producing `store_totals` after mapping and indexing.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expand Account, Period, and Store Groups to Reveal Source Rows

**Observations from Trajectory R08:**  
- Expanding `account`, `period`, and `store` groups sequentially (steps 1–3) made `source_rows` available in the worksheet.  
- Publishing succeeded immediately after these expansions (step 4), confirming the deliverable was met.  
- No intermediate mapping or aggregation steps were required, as `source_rows` became available directly after expansions.  

**Supported Rule:**  
Expanding the three outermost groups (`account`, `period`, `store`) in sequence is sufficient to reveal `source_rows` when the deliverable requires original postings with contextual metadata.  

**Applicability:**  
This applies to work orders where `source_rows` is a required output and the initial worksheet lacks it, but the `starting_stock` includes `base_worksheet` and prerequisites like `account_index`/`dictionary_attached`.  

**Unresolved Cases:**  
- **Untested Possibility:** Could expanding a subset of these groups (e.g., `account` and `store` only) also reveal `source_rows`?  
- **Alternative Explanation:** The order of expansions might not matter, or other operations (e.g., `map_lines`) could achieve the same result in different contexts.  

**Evidence-Ruled-Out Cases:**  
- Skipping any of the three expansions (`account`, `period`, `store`) would leave `source_rows` unavailable, as observed in the initial state of the worksheet.  

**Note:** This rule is provisional and derived from a single trajectory. Further testing is needed to confirm if it generalizes across all cases where `source_rows` is a deliverable.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule:**  
When the required output is `dictionary_attached`, the **load_dictionary** tool must be applied directly. This action produces the target output without requiring prior expansion of store, account, or period groups.  

**Applicability:**  
- **Trajectory ID:** R09  
- **Observations:** The `load_dictionary` action (step 3) successfully generated `dictionary_attached` and allowed publication. No prerequisites (e.g., `source_rows`, `store_expanded`) were explicitly required for this operation in this case.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `expand_store` (step 2) or other expansions are necessary for `load_dictionary` in different configurations. This trajectory’s success does not confirm or refute their necessity.  
- **Ruled Out:** The need for `map_lines`, `index_accounts`, or `aggregate` to achieve `dictionary_attached`. These operations were not performed and did not interfere with the successful outcome.  

**Alternative Explanations:**  
- The `expand_store` step may have been a redundant or exploratory action, as `load_dictionary` succeeded without its output (`source_rows`).  
- The `inspect` step (step 1) may have been used to confirm available resources but was not critical to completing the task.  

**Conclusion:**  
To achieve `dictionary_attached`, prioritize `load_dictionary` directly. Avoid unnecessary expansions unless the task explicitly requires access to grouped data (e.g., `source_rows`). This trajectory confirms the minimal path but does not generalize to cases requiring additional preprocessing.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: `map_lines` Dependency Chain for Reporting-line Detail

**Supported Rule**:  
When the required output is `mapped_rows` (as in "Reporting-line detail" work orders), the necessary processing sequence involves:  
1. Expanding the **period** group (`expand_period`) to unlock time-bound data.  
2. Indexing accounts (`index_accounts`) to link source accounts to supplier records (requires `account_expanded` from starting stock).  
3. Expanding the **store** group (`expand_store`) to expose `source_rows` (prerequisite for `map_lines`).  
4. Applying `map_lines` to assign reporting lines to postings.  

**Applicability**:  
- This chain applies when `starting_stock` includes `account_expanded` and `dictionary_attached`, as seen in trajectory **R10**.  
- The order of expansions (`expand_period` before `expand_store`) may be arbitrary but was effective here.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_store` precede `expand_period`? The evidence does not rule this out.  
- **Alternative Explanations**: The success might depend on `account_index` being generated before `map_lines`, but other dependencies (e.g., `period_expanded`) are not strictly tied to `map_lines` itself.  

**Evidence from R10**:  
- `expand_period` and `expand_store` unlocked prerequisites for `index_accounts` and `map_lines`.  
- `index_accounts` relied on `account_expanded` (already in starting stock).  
- `map_lines` required `source_rows` from `expand_store`.  

**Limitations**:  
A single trajectory cannot confirm that this sequence is universally optimal or required. Other configurations (e.g., reordering expansions) may work but were not tested here.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Period Expansion Requires Prior Mapping**

**Observations:**  
In trajectory `R11`, the attempt to call `expand_period` failed immediately, voiding the candidate. The available outputs at that step included `account_index` and `dictionary_attached`, but **not** `mapped_rows` (produced by `map_lines`). The required output `period_expanded` was never generated, and the terminal outcome confirms the work order was scrapped due to invalid processing.

**Established Rule:**  
- **`expand_period` requires `mapped_rows` as a prerequisite.**  
  The failure indicates that `expand_period` cannot be applied without first mapping source rows via `map_lines`. This aligns with the system's dependency logic: processing steps are single-use and void if prerequisites are unmet.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:**  
  - Expanding a period group (`expand_period`) without first mapping source rows (`map_lines`).  
  - Reordering operations to skip `map_lines` when `mapped_rows` is explicitly required for downstream steps.  

- **Untested:**  
  - Whether `expand_period` could succeed if `map_lines` were applied **after** `expand_period` (though this would likely fail due to the irreversibility of expansions).  
  - Whether `expand_period` could bypass `mapped_rows` if the worksheet already contained pre-mapped data (not confirmed here).  

**Alternative Explanations:**  
- The failure might also stem from an unexposed period group (e.g., if `expand_period` was applied to a group that was never exposed). However, the evidence directly links the void to the missing `mapped_rows`, which is a known prerequisite for period materialization.  

**Applicability:**  
This rule applies to tasks requiring `period_expanded` as a deliverable. Always verify that `mapped_rows` is available **before** invoking `expand_period`.  

**Unresolved Cases:**  
- Whether `expand_period` depends on other prerequisites (e.g., `account_index` or `dictionary_attached`). The trajectory does not confirm this, though the presence of these outputs was not a factor in the failure.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Prerequisite Validation for Indexing

**Supported Rule:**  
The `index_accounts` operation requires prerequisite outputs (e.g., `dictionary_attached` or `mapped_rows`) to succeed. In trajectory **R12**, attempting `index_accounts` directly after `expand_store` failed with a `candidate_void`, indicating missing dependencies. This establishes that **`index_accounts` cannot be applied without prior preparation** of necessary data structures.

**Applicability:**  
- **Ruled Out:** Applying `index_accounts` without first attaching the account dictionary (`load_dictionary`) or mapping source rows (`map_lines`) is invalid in this context.  
- **Untested Possibility:** If `load_dictionary` or `map_lines` had been executed before `index_accounts`, success might have been achievable. However, this remains unverified in this trajectory.

**Unresolved Cases:**  
- No evidence confirms whether `index_accounts` depends on `dictionary_attached` or `mapped_rows` specifically. Alternative dependencies (e.g., `period_expanded`) are not ruled out.  
- A single failure does not establish a universal rule; other trajectories may show different dependencies.  

**Observations Cited:**  
- Trajectory **R12** failed at step 4 (`index_accounts`) due to `candidate_void`, with `dictionary_attached` and `mapped_rows` missing from `available_outputs`.  
- `load_dictionary` and `map_lines` were not invoked, suggesting their outputs were untested as prerequisites.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Store Expansion Prerequisites

**Supported Rule**:  
To produce `store_expanded`, the expansion operation must be preceded by resolving dependencies such as `map_lines` or `index_accounts`. Attempting `expand_store` without these prerequisites voids the candidate, as seen in trajectory **R13** (step 4).  

**Applicability**:  
- **Failed Case**: In **R13**, `expand_store` was attempted after `expand_account` but failed due to missing prerequisites (e.g., `mapped_rows` or `account_index`).  
- **Untested Possibility**: The correct sequence might involve `map_lines` → `aggregate` → `expand_store` or `index_accounts` → `expand_store`, but this remains unverified.  

**Unresolved Cases**:  
- The exact prerequisite for `expand_store` (e.g., `mapped_rows`, `account_index`, or another step) is not confirmed by the evidence.  
- Alternative paths (e.g., `load_dictionary` → `expand_store`) are not ruled out but untested.  

**Observations**:  
- Trajectory **R13** confirms that `expand_store` cannot be applied in isolation without prior processing.  
- The failure highlights the need to validate prerequisites before expansion operations.  

**Preserved Alternatives**:  
- `index_accounts` may be required before `expand_store`.  
- `map_lines` might be a necessary precursor to aggregation or expansion.  

This skill emphasizes dependency validation for expansion operations, avoiding premature application of `expand_store`.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Account Expansion Precedence

**Observations:**  
- Expanding the account group (`expand_account`) successfully produced `account_expanded` (Step 2, Reward +1).  
- Subsequent attempts to load the dictionary (`load_dictionary`) voided the candidate (Step 4), suggesting a missing prerequisite or invalid state.  

**Supported Rule:**  
Expanding the account group is a necessary step when `account_expanded` is required for downstream operations. This step must precede actions dependent on account group data.  

**Untested Possibility:**  
The failure of `load_dictionary` may stem from missing prerequisites (e.g., unattached dictionary, incomplete expansions) rather than the operation itself.  

**Evidence-Ruled-Out Case:**  
The trajectory confirms that applying `load_dictionary` without resolving its prerequisites (e.g., dictionary attachment, valid expansions) results in immediate candidate voiding.  

**Unresolved Cases:**  
- Whether `load_dictionary` requires prior `index_accounts` or `expand_store` steps.  
- If the dictionary attachment depends on `account_expanded` being fully processed.  

**Trajectory Reference:**  
- R14: `expand_account` succeeded (Step 2), but `load_dictionary` failed (Step 4).  

**Alternative Explanations:**  
- The dictionary might require `account_index` (from `index_accounts`) before attachment.  
- Resource constraints (e.g., work units) could have indirectly caused the failure, though not directly indicated.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Prerequisite Validation for Mapping Operations

**Observations from Trajectory R15:**
- The `map_lines` operation failed (voided the candidate) when executed after `index_accounts` but before `expand_store` or `aggregate`.
- The `account_index` was successfully created, but the `store_expanded` and `mapped_rows` were missing from available outputs at the time of the failed `map_lines` call.
- The required deliverable (`store_totals`) was never produced, indicating the `aggregate` tool was not applied.

**Supported Rules:**
1. **Prerequisite Dependency:**  
   `map_lines` requires prior completion of `expand_store` (to expose store groups) and availability of `mapped_rows` (which depends on `source_rows`). The failure in R15 suggests `map_lines` was applied without these prerequisites, invalidating the operation.

2. **Order of Operations:**  
   The correct sequence likely involves:  
   `index_accounts` → `expand_store` → `map_lines` → `aggregate` (to produce `store_totals`).  
   Skipping `expand_store` (as in R15) blocks access to necessary data for mapping.

**Unresolved Cases:**
- **Untested Possibility:** Could `map_lines` succeed if `expand_store` was performed first? (Not confirmed in this trajectory.)
- **Evidence-Ruled-Out:** Applying `map_lines` without `expand_store` or `source_rows` is invalid (per R15’s failure).

**Alternative Explanations:**  
The failure might also stem from missing `source_rows` (not explicitly addressed in the trajectory). However, the observed dependency on `expand_store` is strongly implied by the voided `map_lines` attempt.  

**Applicability:**  
This skill applies to tasks requiring `mapped_rows` and `store_totals`, where expansion operations are explicitly required before mapping or aggregation.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Prerequisite Validation for Mapping Operations

**Supported Rules:**
- **Mapping Dependency:** `map_lines` requires `account_index` to be completed before execution. The trajectory shows that attempting `map_lines` without first building the account index via `index_accounts` caused irreversible failure (observed in step 4 of R16).
- **Resource Efficiency:** Expanding groups (`expand_store`, `expand_account`, `expand_period`) and attaching dictionaries (`load_dictionary`) are preparatory steps that do not consume work units, making them cost-effective to execute early.

**Applicability:**
- This rule applies when `map_lines` is part of the processing chain. The absence of `account_index` in available outputs (as seen in R16) invalidates `map_lines`, regardless of other prerequisites like `source_rows` or `dictionary_attached`.

**Unresolved Cases:**
- The necessity of `index_accounts` is inferred but not explicitly confirmed by the public interface. While `map_lines` depends on account indexing (implied by its purpose), the tool descriptions do not explicitly state this dependency. Alternative explanations (e.g., `source_rows` alone sufficing) remain possible but are ruled out by the evidence of failure in R16.

**Observations from R16:**
- Step 2: `expand_store` successfully generated `source_rows`, which are required for `map_lines`.
- Step 3: `load_dictionary` completed without issue, indicating dictionary attachment is not a blocker for mapping.
- Step 4: `map_lines` failed immediately, suggesting a missing prerequisite (likely `account_index` from `index_accounts`). This aligns with the hypothesis that indexing is required before mapping.

**Actionable Insight:**
Always verify that `index_accounts` is completed before invoking `map_lines`. This avoids voiding the candidate and ensures the mapping operation can proceed with valid account-to-record links.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Indexing and Mapping Workflow

**Supported Rules:**
- **Index accounts first:** The `index_accounts` operation must be completed before any mapping or aggregation steps. This establishes the account index required for subsequent processing.
- **Map lines before aggregation:** The `map_lines` operation is a prerequisite for `aggregate`. Without `mapped_rows`, attempting `aggregate` voids the candidate (as seen in step 4 of trajectory R17).

**Applicability:**
- This sequence applies when the deliverable requires `mapped_rows` (e.g., reporting-line detail). If `aggregate` is also needed, it must follow `map_lines`.

**Unresolved Cases:**
- **Alternative paths:** The trajectory does not test whether `map_lines` could be skipped if `mapped_rows` already exists in the starting stock. However, the evidence rules out running `aggregate` without `mapped_rows`.

**Observations from R17:**
- `index_accounts` succeeded (step 2), but `aggregate` failed (step 4) due to missing `mapped_rows`.
- The required output `mapped_rows` was never generated, as `map_lines` was not executed. This confirms the dependency: `map_lines` → `aggregate`.

**Key Takeaway:**  
Always execute `map_lines` after `index_accounts` to produce `mapped_rows` before attempting `aggregate`. Skipping this step voids the candidate.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Store Expansion Dependency

**Observations:**  
- In trajectory R18, the required output `store_expanded` was not completed despite performing `expand_account` and `expand_period`.  
- The failed publication occurred because `store_expanded` was missing from available outputs, even though `account_expanded` and `period_expanded` were present.  
- The `expand_store` tool was not invoked in this trajectory.  

**Established Rules:**  
- To satisfy a work order requiring `store_expanded`, the `expand_store` tool must be applied.  
- Expanding account or period groups alone does not fulfill the requirement for `store_expanded`.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** Expanding account/period groups alone suffices for `store_expanded` (evidenced by the rejected publication).  
- **Untested:** Whether `expand_store` could have been skipped if `store_expanded` was already present in starting_stock (not checked here).  

**Alternative Explanations Preserved:**  
- The supplier’s batch might have pre-processed `store_expanded`, but this was not verified.  
- Other dependencies (e.g., `mapped_rows` or `store_totals`) might also be required for publication, though they were not explicitly tested in this case.  

**Applicability:**  
This rule applies to work orders explicitly targeting `store_expanded` as a deliverable. Further testing is needed to confirm if `expand_store` is universally required or if exceptions exist (e.g., pre-existing outputs).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Index Accounts for Account Index Delivery

**Supported Rule**:  
When the required deliverable is the `account_index` (linking source accounts to supplier record keys), the `index_accounts` tool **must be applied** to generate this output. This is the only tool in the interface that produces `account_index`.

**Applicability**:  
- **Required Output**: `account_index`  
- **Prerequisite**: Availability of `account_expanded` (from starting_stock in this case).  
- **Action**: Call `index_accounts` **before** attempting to publish.  

**Observations from Trajectory R19**:  
- The `account_index` was missing in `available_outputs` at publication attempt.  
- The `index_accounts` tool was never invoked, leading to a rejected publication.  
- The `expand_store` step (producing `source_rows`) is unrelated to generating `account_index`.  

**Untested Possibility**:  
Whether `index_accounts` requires additional prerequisites beyond `account_expanded` (e.g., a dictionary attachment or mapping).  

**Evidence-Ruled-Out Cases**:  
- Using `aggregate`, `map_lines`, or `expand_*` tools to generate `account_index` (none of these produce it).  
- Publishing without `account_index` (explicitly rejected in R19).  

**Alternative Explanations**:  
- The `load_dictionary` tool might be required before `index_accounts`, but this was not tested in R19.  
- The `inspect` step could clarify prerequisites, but the trajectory did not use it for this purpose.  

**Conclusion**:  
To fulfill deliverables requiring `account_index`, prioritize calling `index_accounts` after ensuring `account_expanded` is available. Trajectory R19 confirms that omitting this step results in publication failure.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Work Order `ledger-r06-training-20`

**Observed Conditions and Supported Rules**  
- **Expanding period and store groups** (`expand_period`, `expand_store`) and **mapping lines** (`map_lines`) are necessary steps to generate `source_rows` and `mapped_rows`, which are prerequisites for the deliverable.  
- **Aggregation** (`aggregate`) produces `store_totals`, which may be required for publication, as it was completed before the failed submission.  
- **Publication fails** if the worksheet does not fully meet the deliverable requirements, even if all steps are technically valid (e.g., `source_rows` were present but publication was rejected).  

**Applicability**  
- The sequence `index_accounts → expand_period → expand_store → map_lines → aggregate → publish` is a plausible path for this work order.  
- However, the failure of the final `publish` step indicates that **additional conditions** (e.g., specific output completeness, resource constraints, or deliverable alignment) may not have been satisfied.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled out**: The presence of `source_rows` alone is insufficient for publication (as seen in trajectory R20).  
- **Untested**: Whether **alternative output combinations** (e.g., skipping aggregation or using different expansion orders) could still meet the deliverable.  

**Unresolved Cases**  
- The exact criteria for publication success are not fully clarified by this trajectory.  
- The role of `dictionary_attached` and `account_index` in the deliverable remains unexplored.  

**Citation**  
Trajectory R20 shows that even with all required outputs (`source_rows`, `mapped_rows`, `store_totals`), publication may fail due to unmet deliverable conditions.
</trajectory_skill>