<trajectory_skill id="R01">


### Provisional Skill: Period Expansion for Handoff

**Supported Rule**:  
When the required deliverable is `period_expanded`, expanding the period group using `expand_period` is necessary to materialize the period key on the worksheet. This action directly produces the required output and enables successful publication.

**Applicability**:  
- Confirmed by trajectory **R01**: After `expand_period` was applied, the output `period_expanded` became available, allowing publication to succeed.  
- The work order explicitly required `period_expanded` as the target, and no other outputs (e.g., `mapped_rows`, `store_totals`) were needed for this task.

**Unresolved Cases**:  
- **Untested Possibility**: Whether other operations (e.g., `load_dictionary`, `index_accounts`) could also enable publication if `period_expanded` were missing.  
- **Evidence-Ruled-Out Possibility**: Aggregation (`aggregate`) or mapping (`map_lines`) were unnecessary here, as the deliverable did not require store-level totals or reporting lines.  

**Alternative Explanations**:  
- The task could theoretically be completed with fewer calls (minimum 2: `expand_period` + `publish`), but the trajectory used 4 calls (including redundant inspections).  
- The `inspect` steps did not alter the outcome but may have been used to confirm state changes.  

**Observations**:  
- Trajectory **R01** establishes that `expand_period` is sufficient for this specific deliverable.  
- No conflicts with single-use processing rules were observed, as `expand_period` was applied only once.  

**Note**: A single example (R01) does not rule out scenarios where additional steps might be required if the worksheet had missing prerequisites or conflicting operations.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Store Group Expansion for Store Key Materialization

**Established Observations (R02):**  
- Expanding the store group (`expand_store`) directly produces the required `store_expanded` output, fulfilling the "Store handoff" work order target.  
- The trajectory confirms that `store_expanded` is sufficient for publication, even when other group expansions (e.g., `expand_period`) are performed first.  

**Untested Possibilities:**  
- Whether `expand_account` or `index_accounts` is ever required for store key materialization (not invoked in this case).  
- Whether alternative sequences (e.g., skipping `expand_period`) could also achieve the deliverable.  

**Ruled-Out Cases:**  
- The need for `map_lines` or `aggregate` in this specific task, as their outputs (`mapped_rows`, `store_totals`) were not required for publication.  

**Limitations:**  
This single trajectory cannot establish that `expand_store` is *always* sufficient for `store_expanded`. Alternative contexts (e.g., nested groups, missing dictionaries) might necessitate additional steps.  

**Preserved Explanations:**  
- The success of `expand_store` may depend on the worksheet’s initial state (e.g., `dictionary_attached` already present).  
- The `expand_period` step may have been redundant here but could be meaningful in workflows requiring temporal grouping.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Account Expansion for Materializing Source Accounts

**Supported Rule**:  
When the required output is `account_expanded` (materializing original source account codes), **expanding the account group** (`expand_account`) is necessary to produce this output. This step directly fulfills the deliverable and enables publication.

**Applicability**:  
- **Required**: If the target explicitly demands `account_expanded` (as in this task), `expand_account` must be applied.  
- **Optional**: Expanding other groups (e.g., `expand_period`, `expand_store`) may be performed but are **not required** for this deliverable, as demonstrated by the successful outcome in trajectory **R03** without them.  

**Unresolved Cases**:  
- **Untested Possibility**: Could other expansions (e.g., `expand_period`) be prerequisites for `expand_account` in some configurations?  
- **Evidence-Ruled Out**: No evidence suggests that `expand_period` or `expand_store` are mandatory for achieving `account_expanded` in this instance.  

**Alternative Explanations**:  
- The trajectory may have included non-essential steps (e.g., expanding `period`/`store`) for unrelated reasons (e.g., preparatory work for a different deliverable). However, the task succeeded without them, indicating they are not strictly required here.  

**Observations from R03**:  
- `expand_account` directly produced `account_expanded` and `source_rows`, satisfying the target.  
- Publication succeeded immediately after this step, confirming it met the deliverable.  
- Other expansions did not contribute to the required output but were not disallowed by the system.  

**Limitation**:  
A single example cannot confirm whether other expansions are universally unnecessary. Future tasks should verify if `expand_account` alone suffices or if additional steps are context-dependent.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Direct Indexing for Account Handoff

**Supported Rule:**  
When the required output is `account_index` and the starting_stock includes `base_worksheet` and `dictionary_attached`, applying `index_accounts` directly completes the task without needing prior expansions (e.g., `expand_account`, `expand_store`, or `map_lines`).  

**Applicability:**  
- Confirmed by trajectory **R04**, where `index_accounts` succeeded immediately after inspection, producing the required `account_index` and enabling publication.  
- No prerequisites (e.g., expanded groups or mapped rows) were required in this case, as the `base_worksheet` and `dictionary_attached` provided sufficient context for indexing.  

**Unresolved Cases:**  
- **Untested Possibility:** Whether prior expansions (e.g., `expand_account`) might be required if the `base_worksheet` lacks explicit account groupings.  
- **Evidence-Ruled-Out Case:** The need for `map_lines` or `aggregate` in this specific task, as they were unused and the deliverable was achieved without them.  

**Alternative Explanations Preserved:**  
- The `base_worksheet` may already contain pre-grouped account data, bypassing the need for expansions.  
- The `dictionary_attached` could implicitly resolve account mappings, avoiding separate indexing steps.  

**Trajectory Reference:**  
- **R04** (steps 2–4): `index_accounts` alone completed the required output, validated by publication success.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: `Map Lines with Index and Expansion`

**Supported Rule**:  
When the required output is `mapped_rows` and the starting_stock includes `dictionary_attached`, `period_expanded`, and `store_expanded`, the sequence **`index_accounts` → `expand_account` → `map_lines` → `publish`** reliably fulfills the deliverable. This applies to work orders targeting reporting-line assignment with pre-attached dictionaries and expanded periods/stores.

**Applicability**:  
- **Established by**: Trajectory R05 (observed steps 1–4).  
- **Prerequisites**:  
  - `dictionary_attached` (already in starting_stock).  
  - `period_expanded` and `store_expanded` (already in starting_stock).  
  - No prior `account_expanded` or `source_rows` (required for `map_lines`).  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**:  
  - No need for `load_dictionary` (dictionary already attached).  
  - No need for `aggregate` (target is `mapped_rows`, not `store_totals`).  
- **Untested**:  
  - Whether `expand_account` is strictly necessary if `source_rows` are already available.  
  - Whether `index_accounts` could be skipped if account mappings are pre-indexed.  

**Alternative Explanations**:  
- If `source_rows` were missing, `expand_account` might be redundant.  
- If `dictionary_attached` were absent, `load_dictionary` would likely precede `index_accounts`.  

**Note**: This rule is provisional and derived from a single trajectory. It assumes starting_stock conditions and does not generalize to cases requiring `aggregate` or `load_dictionary`.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: *Mapping Lines for Reporting-Line Detail*

**Observed Conditions (R06):**  
- The required output `mapped_rows` was achieved by applying `map_lines` after prerequisites `dictionary_attached` (from `load_dictionary`) and `account_index` (from `index_accounts`) were completed.  
- The trajectory confirms that these three steps (load dictionary → index accounts → map lines) are **sufficient** to meet the deliverable "Reporting-line detail" when starting stock includes `source_rows` and expanded groups (`account_expanded`, etc.).  

**Evidence Rules Out:**  
- **Redundant processing**: Reapplying `load_dictionary`, `index_accounts`, or `map_lines` after their outputs exist would void the candidate (as per "single-use processing" rules).  
- **Unnecessary aggregation**: The `aggregate` tool was not required here, as the deliverable did not demand `store_totals`.  

**Untested Possibilities:**  
- Whether `map_lines` is **always** required if `mapped_rows` is missing (e.g., if `source_rows` were already mapped in starting stock).  
- Whether alternative orders (e.g., `index_accounts` before `load_dictionary`) could achieve the same result (though this trajectory’s success suggests dependency on `dictionary_attached` first).  

**Applicability:**  
This skill applies to work orders targeting `mapped_rows` with missing prerequisites. It assumes starting stock includes `source_rows` and expanded groups.  

**Unresolved Cases:**  
- Scenarios where `mapped_rows` is already present in starting stock (no need for `map_lines`).  
- Cases requiring `aggregate` for deliverables involving `store_totals`.  

**Cited Trajectory:** R06 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Store Close Schedule Delivery

**Supported Rule:**  
To deliver `store_totals` for periods, stores, and reporting lines, **index accounts**, **map lines**, and **aggregate** must be executed in sequence, followed by **publish**. This trajectory confirms that these three processing steps (indexing, mapping, aggregation) are necessary and sufficient when the worksheet already contains expanded groups (`account_expanded`, `period_expanded`, `store_expanded`) and the `dictionary_attached` is present.

**Applicability:**  
- **Required Prerequisites:**  
  - `account_expanded`, `period_expanded`, `store_expanded`, and `dictionary_attached` must be available (as in this trajectory).  
  - `source_rows` must exist to enable `map_lines`.  
- **Ordering:** The sequence `index_accounts → map_lines → aggregate` is valid here, though reordering may be permissible if dependencies are met (e.g., `map_lines` requires `source_rows`, which is already present).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_account`, `expand_period`, or `expand_store` be reapplied if their outputs were missing? (Not ruled out by this trajectory.)  
- **Alternative Explanations:** If `source_rows` were missing, `map_lines` would fail. This trajectory assumes `source_rows` is already present.  

**Evidence from Trajectory R07:**  
- The steps `index_accounts`, `map_lines`, and `aggregate` were required to produce `account_index`, `mapped_rows`, and `store_totals`, which satisfied the deliverable.  
- Publication succeeded only after all three processing steps completed.  
- No expansion tools were needed because their outputs were already in `starting_stock`.  

**Limitation:**  
A single trajectory cannot confirm that this sequence is universally required. Other configurations (e.g., missing expansions, different output names) might necessitate additional steps.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expansion Order for Source Rows

**Rule:**  
When the target deliverable requires `source_rows` (original postings with period, store, source account, and signed amount), expanding groups in the sequence **`expand_period` → `expand_store` → `expand_account`** is a valid approach to unlock the required data. This sequence was successful in trajectory **R08**, where `source_rows` became available after all three expansions and enabled publication.

**Applicability:**  
This pattern applies when the worksheet requires exposing nested groups (period, store, account) to reveal `source_rows`. The expansions must be performed in order, as each subsequent expansion depends on the prior one being completed (e.g., `expand_account` likely resolves final mappings to produce `source_rows`).

**Unresolved Cases:**  
- **Untested Possibility:** Could a different expansion order (e.g., `expand_account` first) also yield `source_rows`? The evidence does not rule this out, as the trajectory only demonstrates one valid path.  
- **Alternative Explanation:** The `source_rows` might have been indirectly dependent on the `account_index` or `dictionary_attached` (already present in starting_stock), but the observed steps explicitly required the three expansions.  

**Evidence from R08:**  
- After `expand_period`, `expand_store`, and `expand_account`, `source_rows` appeared in available_outputs.  
- Publication succeeded only after all three expansions, confirming their necessity for the deliverable.  

**Note:** A single example cannot establish an "always" rule. Other trajectories may require different sequences or additional steps (e.g., `map_lines` or `aggregate`).
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: Dictionary Attachment Workflow

**Supported Rule:**  
When the required output is `dictionary_attached`, the correct action is to invoke the `load_dictionary` tool. This directly produces the necessary output without requiring prior expansions unless `account_expanded` is explicitly missing from available outputs.

**Applicability:**  
- **Trajectory R09** confirms that `load_dictionary` successfully achieves `dictionary_attached` when called after inspecting the worksheet.  
- The `expand_account` step in R09 was likely a preparatory action to generate `account_expanded` (initially missing), but the tool description for `load_dictionary` does not explicitly require this. Thus, `expand_account` may be an unnecessary step in this case.

**Unresolved Cases:**  
- Whether `expand_account` is a prerequisite for `load_dictionary` remains untested. The evidence does not rule out the possibility that `load_dictionary` could succeed without `account_expanded`, but the trajectory shows it was done in this instance.  
- Alternative explanations exist: `expand_account` might have been performed to fulfill a hidden dependency not documented in the tool descriptions.  

**Observations:**  
- `load_dictionary` is sufficient for the target `dictionary_attached` (R09, step 3).  
- `expand_account` does not appear to be strictly required for `load_dictionary` success, though it was used here.  

**Conclusion:** Prioritize `load_dictionary` when the deliverable is `dictionary_attached`. Re-evaluate `expand_account` necessity in future cases unless explicitly required by missing outputs.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Reporting Line Assignment Workflow

**Supported Rules:**
- To deliver `mapped_rows`, **expand_store** must be executed first to unlock store group data, followed by **index_accounts** to link accounts to supplier records.  
- **expand_account** is required to expose `source_rows`, a prerequisite for **map_lines** (which generates `mapped_rows`).  
- **publish** succeeds only after `mapped_rows` is available and all prior steps are completed without voiding the candidate.  

**Applicability:**  
This sequence applies when the work order requires `mapped_rows` and the starting_stock includes `dictionary_attached` and `period_expanded` (as in trajectory R10). The order of expansions (store → account) and indexing is critical to unlock dependencies for mapping.  

**Unresolved Cases:**  
- Alternative paths (e.g., reordering expansions or using `expand_period` first) are not tested here.  
- The role of `period_expanded` in this workflow remains unexplored, as it was not used in the successful trajectory.  

**Evidence from R10:**  
- `expand_store` → `index_accounts` → `expand_account` → `map_lines` → `publish` completed the task in 5 optimal calls.  
- Missing `source_rows` before `expand_account` was resolved by expanding the account group.  
- Publication failed if any step was omitted or reordered (e.g., mapping without `source_rows` would void the candidate).  

**Alternative Explanations:**  
- If `source_rows` were already present in starting_stock, `expand_account` might be skipped.  
- `load_dictionary` (producing `dictionary_attached`) may be redundant if the supplier batch already includes account mappings.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Store Expansion Dependency on Mapping

**Supported Rule**:  
Expanding the store group (`expand_store`) requires the presence of `mapped_rows` (produced by `map_lines`). In trajectory **R11**, the attempt to call `expand_store` failed immediately, voiding the candidate. This indicates that `mapped_rows` was missing as a prerequisite, which is necessary for valid store expansion.

**Applicability**:  
- **Untested Possibility**: If `map_lines` had been executed first to produce `mapped_rows`, `expand_store` might have succeeded.  
- **Evidence-Ruled-Out Case**: The failure of `expand_store` confirms that it cannot be applied without prior mapping. The trajectory shows that `mapped_rows` was not available in the worksheet at the time of expansion, invalidating the operation.

**Unresolved Cases**:  
- Whether other prerequisites (e.g., `period_expanded` or `account_expanded`) might also be required for `expand_store` is untested here.  
- The trajectory does not clarify if `source_rows` (a dependency for `map_lines`) was missing or already present in the base worksheet.  

**Actionable Insight**:  
Always verify that `mapped_rows` exists before invoking `expand_store`. In this case, the failure highlights the need to prioritize `map_lines` in the workflow.  

**Cited Evidence**:  
- Trajectory **R11** step 4: `expand_store` caused irreversible failure due to missing prerequisites.  
- Available outputs at step 4 lacked `mapped_rows`, confirming the dependency.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Indexing Requires Dictionary Attachment**

**Supported Rule:**  
To execute `index_accounts` successfully, the `dictionary_attached` output must be present. This is inferred from the failure in trajectory **R12**, where `index_accounts` was attempted after `expand_account` but without first calling `load_dictionary`. The irreversible failure at step 4 confirms that the prerequisite `dictionary_attached` was missing.

**Applicability:**  
- **Required Prerequisite:** `load_dictionary` must be executed before `index_accounts`.  
- **Observations:** In R12, `source_rows` became available after `expand_account`, but the absence of `dictionary_attached` (which `load_dictionary` produces) caused `index_accounts` to void the candidate.  
- **Unresolved Cases:** Whether `source_rows` alone is sufficient for `index_accounts` (without `dictionary_attached`) remains untested in this trajectory.

**Alternative Explanations:**  
- The failure might also depend on other untested prerequisites (e.g., `period_expanded` or `store_expanded`), but the evidence directly rules out `index_accounts` without `dictionary_attached`.  

**Actionable Insight:**  
For tasks requiring `account_index`, prioritize `load_dictionary` immediately after account expansion to satisfy `index_accounts` dependencies.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Account Expansion Prerequisites

**Supported Rule:**  
To generate `account_expanded`, the `index_accounts` operation must first be completed to create `account_index`. This is evidenced by the failure in trajectory **R13** when `expand_account` was attempted without `account_index`, which caused a void and ended the order. The system explicitly rules out applying `expand_account` without its prerequisite `account_index`.

**Applicability:**  
- **Required Output:** `account_expanded` (as per the work order) depends on `account_index` being present.  
- **Starting Stock Limitation:** `account_index` is not in the initial `starting_stock`, so `index_accounts` must be called before `expand_account`.  
- **Trajectory Evidence:** In **R13**, the agent skipped `index_accounts` and directly called `expand_account`, leading to a void. This confirms the dependency.

**Unresolved Cases:**  
- Whether `load_dictionary` or `map_lines` are required prerequisites for `index_accounts` or `expand_account` (not tested in this trajectory).  
- Whether `dictionary_attached` (already in starting_stock) is sufficient for `index_accounts` to operate (assumed but unverified here).

**Alternative Explanations Preserved:**  
- The failure in **R13** might also be influenced by untested interactions between `dictionary_attached` and `index_accounts`.  
- The `expand_period` step in **R13** succeeded, but its relevance to the required `account_expanded` output remains unproven.  

**Action Plan for Future Tasks:**  
1. Call `index_accounts` to generate `account_index`.  
2. Use `account_index` as a prerequisite for `expand_account`.  
3. Avoid direct use of `expand_account` without verifying `account_index` is present.  
4. Inspect available outputs after each step to confirm prerequisites are met.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: **Avoid applying `load_dictionary` before completing necessary expansions**

#### Observations:
- In trajectory **R14**, the `load_dictionary` operation was applied when the available outputs were `[base_worksheet, dictionary_attached, period_expanded]`. This caused an irreversible failure (`candidate_void`) and ended the work order.
- The `dictionary_attached` was already present in `starting_stock`, suggesting the dictionary was already loaded. Applying `load_dictionary` again may have been redundant or premature.
- The failure occurred despite `dictionary_attached` being available, indicating that **prerequisites for `load_dictionary` might not have been fully met** (e.g., missing expansions like `account_expanded` or `store_expanded`).

#### Applicability:
- **Untested possibility**: The `load_dictionary` might require prior expansions (e.g., `expand_account`) to resolve dependencies before attaching the dictionary.
- **Evidence rules out**: Applying `load_dictionary` when `dictionary_attached` is already present in `starting_stock` is unnecessary and risks failure if prerequisites (e.g., expansions) are unmet.

#### Unresolved Cases:
- Whether `load_dictionary` depends on specific expansions (e.g., `expand_account`) is untested in this trajectory.
- The exact prerequisites for `load_dictionary` are not explicitly documented in the public interface.

#### Alternative Explanations:
- The `dictionary_attached` in `starting_stock` might be invalid or incomplete, but this is not confirmed by the evidence.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Prerequisite Validation for Mapping Operations

**Supported Rule**:  
Before applying `map_lines`, confirm the presence of `source_rows` in available outputs. If absent, prioritize expanding an account group (`expand_account`) to generate them, as this is a prerequisite for mapping.

**Applicability**:  
- Observed in trajectory **R15**: The attempt to use `map_lines` failed because `source_rows` were missing from the initial `starting_stock` and not generated by prior steps.  
- The `index_accounts` step (which produces `account_index`) does not generate `source_rows`, which are required for `map_lines`.  

**Unresolved Cases**:  
- Whether `source_rows` could be derived from other operations (e.g., `expand_store` or `expand_period`) is untested in this trajectory.  
- The evidence rules out `map_lines` being applied directly without `source_rows` (as it caused a void).  

**Alternative Explanations**:  
- If `source_rows` were implicitly present in `base_worksheet` (not explicitly listed in `starting_stock`), the failure might indicate a tool dependency gap. However, the trajectory’s `initially_missing_outputs` explicitly lists `source_rows`, confirming their absence.  

**Actionable Insight**:  
Always inspect available outputs for `source_rows` before invoking `map_lines`. If absent, expand an account group (`expand_account`) to generate them, ensuring compliance with processing dependencies.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Indexing Accounts Before Mapping

**Supported Rule:**  
To successfully execute `map_lines`, the `index_accounts` operation must be completed first. This establishes a prerequisite relationship: *indexing accounts → mapping lines*.  

**Applicability:**  
- Observed in trajectory **R16**: After `expand_account` and `load_dictionary`, the agent attempted `map_lines` but triggered a `candidate_void`. The failure occurred despite having `source_rows` (required for mapping), suggesting the absence of `account_index` (produced by `index_accounts`) was the root cause.  
- The public context confirms `map_lines` requires source data, but does not explicitly state dependency on `account_index`. However, the failure implies an implicit dependency.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `map_lines` succeed if `index_accounts` is executed *before* `expand_account`? The trajectory does not test this reorder.  
- **Alternative Explanation:** The `candidate_void` might have resulted from another missing prerequisite (e.g., incomplete period/store expansions). However, the presence of `period_expanded` and `store_expanded` in starting_stock rules out their absence as the cause.  

**Actionable Insight:**  
In future tasks, prioritize `index_accounts` immediately after `expand_account` to satisfy prerequisites for `map_lines`. Avoid assuming all required outputs are implicitly available.  

**Cited Evidence:**  
- Trajectory R16: `map_lines` failed after `expand_account` and `load_dictionary`, but `index_accounts` was never called.  
- Public context: `map_lines` replaces `source_rows` with `mapped_rows`, but does not specify dependency on `account_index`.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Mapping Precedence for Reporting-Line Assignment

**Supported Rule**:  
To deliver `mapped_rows` (reporting-line detail), **index accounts** first (`index_accounts`) to create an account index, then **map lines** (`map_lines`) to assign reporting lines. Aggregation (`aggregate`) is unnecessary unless `store_totals` is explicitly required.

**Applicability**:  
- Observed in trajectory **R17**:  
  - `index_accounts` was correctly applied first (Step 2), producing `account_index`.  
  - However, `map_lines` (required to generate `mapped_rows`) was **never executed**.  
  - Instead, `aggregate` was called (Step 4), which failed because:  
    - `aggregate` requires `mapped_rows` as input (via `map_lines`), but this prerequisite was unmet.  
    - The operation voided the candidate, ending the order prematurely.  

**Untested Possibility**:  
- Whether `load_dictionary` or `expand_*` operations (e.g., `expand_store`) were needed to prepare data for `map_lines`. These were not tested in R17.  

**Evidence-Ruled-Out Cases**:  
- Using `aggregate` before `map_lines` is invalid for this task. The attempt in R17 confirmed this: applying `aggregate` without `mapped_rows` voided the candidate.  

**Alternative Explanations**:  
- The trajectory might have prioritized aggregation mistakenly, assuming `mapped_rows` was already present. However, the starting_stock explicitly listed `source_rows`, not `mapped_rows`, confirming the need for `map_lines`.  

**Actionable Insight**:  
Always verify that `map_lines` is executed **before** any aggregation steps when `mapped_rows` is the target deliverable.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Expand Account Group to Fulfill Required Output**

**Supported Rule**:  
To meet the required deliverable of `account_expanded`, the `expand_account` tool must be applied. The trajectory shows that publication failed when `account_expanded` was missing from available outputs, even though `expand_period` and `expand_store` were executed. This establishes that the required output is explicitly tied to the `account_expanded` state, not other expansions.

**Applicability**:  
- **Required Output**: The work order explicitly demands `account_expanded` as the target.  
- **Prerequisite**: `expand_account` must be performed before publication, as other expansions (e.g., `expand_period`, `expand_store`) do not satisfy this requirement.  

**Observations from Trajectory R18**:  
- After inspecting the worksheet, the agent expanded `period` and `store` groups but **did not execute `expand_account`**.  
- Publication failed because `account_expanded` was not in `available_outputs`, confirming that this step is **necessary** for success.  

**Untested Possibility**:  
Whether `expand_account` alone would suffice if other expansions (e.g., `expand_period`, `expand_store`) were unnecessary for the deliverable.  

**Evidence-Ruled-Out Cases**:  
- Expanding non-account groups (e.g., `period`, `store`) **does not fulfill** the required `account_expanded` output.  
- Publication cannot succeed without `account_expanded` in `available_outputs` (trajectory R18).  

**Alternative Explanations**:  
- The work order might implicitly require additional steps (e.g., `map_lines` or `index_accounts`) alongside `expand_account`, but this trajectory does not test those dependencies.  
- The failure to publish could also stem from missing prerequisites for `expand_account` (e.g., unattached dictionary or incomplete index), though these are not confirmed here.  

**Action**:  
In future tasks, prioritize `expand_account` as the first step when `account_expanded` is the required output, unless evidence suggests otherwise.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Account Index Dependency**

**Observations Establish:**  
- To deliver the `account_index` output, the `index_accounts` tool must be applied **after** expanding the account group (`expand_account`).  
- The trajectory shows that `expand_account` produces `account_expanded` and `source_rows` (observed in step 2), but the required `account_index` was never generated.  
- Publication failed because the required output (`account_index`) was missing, despite `expand_account` being completed.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `index_accounts` requires additional prerequisites (e.g., `dictionary_attached` from `load_dictionary`) or if `source_rows` alone suffices.  
- **Ruled Out:** The assumption that `expand_account` alone fulfills the deliverable (it only produces `account_expanded` and `source_rows`, not `account_index`).  

**Applicability & Alternatives:**  
- This rule applies to work orders targeting `account_index`: `expand_account` → `index_accounts` → `publish`.  
- Alternative paths (e.g., reordering steps, using `load_dictionary` first) are not confirmed by this trajectory.  

**Cited Trajectory:** R19 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**Avoid mapping source_rows when the required output is explicitly "source_rows."**  

#### Observations:  
- In trajectory **R20**, the work order required **source_rows** as the deliverable.  
- The agent performed **`map_lines`**, which replaces **source_rows** with **mapped_rows**, leading to a **publication rejection**.  
- **`source_rows`** were present in available outputs after **`expand_account`** (step 3), but were overwritten by **`map_lines`** (step 4), violating the deliverable requirement.  

#### Applicability:  
- If the required output is **source_rows**, **`map_lines`** should be skipped to preserve them.  
- **`expand_account`** and **`expand_store`** may be necessary to unlock **source_rows** (as seen in R20), but **mapping** must be avoided unless the deliverable explicitly requires **mapped_rows**.  

#### Untested Possibilities vs. Ruled-Out Cases:  
- **Untested**: Could **`source_rows`** be generated via another tool (e.g., **`expand_account`** or **`expand_store`**) without requiring **`map_lines`**?  
- **Ruled Out**: Using **`map_lines`** when **source_rows** are the required output **directly causes failure**, as seen in R20.  

#### Notes:  
- A single example (R20) cannot confirm an **always**/**never** rule. Alternative explanations (e.g., misconfigured deliverable requirements) remain possible.  
- Future tasks should verify whether **`source_rows`** are inherently present in the base worksheet or require expansions to become accessible.
</trajectory_skill>