<trajectory_skill id="R01">


### Provisional Skill: Expand Account Group for Required Output

**Supported Rule**:  
When the required output is `account_expanded`, applying the `expand_account` tool is necessary to materialize the original source account codes on the worksheet. This action directly produces the required output and enables successful publication.

**Applicability**:  
- **Observations**: In trajectory R01, `expand_account` was applied, producing `account_expanded` and allowing publication. The task succeeded with this step, confirming its necessity.  
- **Evidence**: The `available_outputs` included `account_expanded` after `expand_account` was executed, and publication was accepted without further processing.  

**Unresolved Cases**:  
- **Untested Possibilities**: Whether other operations (e.g., `load_dictionary` or `index_accounts`) could also enable publication for this task.  
- **Ruled-Out Cases**: The need for `map_lines` or `aggregate` is excluded here, as their outputs (`mapped_rows`, `store_totals`) were not required for the deliverable.  

**Alternative Explanations**:  
- A single example (R01) cannot confirm that `expand_account` is *always* sufficient. Other scenarios might require additional steps (e.g., if `account_expanded` depends on prior dictionary attachment).  
- Reordering steps (e.g., inspecting before expanding) does not affect correctness but may optimize efficiency.  

**Trajectory Reference**:  
- R01: `expand_account` → `account_expanded` → `publish` (accepted).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Period Expansion for Handoff

**Supported Rule**:  
To materialize the period key on records for a "Period handoff" task, **expanding the period group** (`expand_period`) is necessary when the required output is `period_expanded`. This step was confirmed in trajectory **R02**, where `expand_period` was applied after `expand_account`, leading to the availability of `period_expanded` and successful publication.

**Applicability**:  
- **Established by observations**: In R02, the `expand_period` tool directly produced the required `period_expanded` output, which was validated by the terminal `task_success` and `correct_submission`.  
- **Resource constraints**: The trajectory used 4 calls (optimal minimum was 3), suggesting that `expand_account` and `expand_period` were both required to satisfy dependencies, even though the work order only explicitly required `period_expanded`.

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Alternative sequences (e.g., skipping `expand_account` or using `expand_store` first) were not evaluated in this trajectory. The evidence does not rule out other paths that might achieve `period_expanded` under different conditions.  
- **Ruled out**: The trajectory confirms that **reusing existing outputs** (e.g., `account_index` from `starting_stock`) is valid, but applying an operation twice (e.g., re-expanding `period`) would void the candidate, as per the "single-use processing" rule.

**Unresolved Cases**:  
- Whether `expand_period` is universally required for all "Period handoff" tasks, or if other tools (e.g., `aggregate` or `map_lines`) could indirectly enable `period_expanded` in different configurations.  
- The role of `account_index` in this workflow remains unproven as a prerequisite for `expand_period` in this specific case.  

**Preserved Explanations**:  
- The success in R02 may depend on the initial availability of `account_index` and the specific grouping keys required for aggregation. Alternative workflows might exist if the supplier’s batch already contains period keys, bypassing the need for expansion.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Store Expansion for Key Materialization

**Supported Rule:**  
When the required deliverable is `store_expanded` (e.g., "store key materialized on its records"), **expanding the store group** via the `expand_store` tool is necessary and sufficient to produce the required output. This was confirmed in trajectory **R03**, where calling `expand_store` directly added `store_expanded` to the worksheet, enabling successful publication.

**Applicability:**  
- **Observations:** In R03, `expand_store` was the only operation directly producing `store_expanded`, which was the target output. Other expansions (`expand_account`, `expand_period`) were performed but were not prerequisites for `store_expanded`.  
- **Resource Efficiency:** The trajectory used the minimal calls (4 total steps: 3 expansions + publish), aligning with the instruction to minimize calls.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** No alternative method for generating `store_expanded` is supported by the evidence in this case. The toolset only allows `expand_store` to produce `store_expanded`, and the trajectory confirmed this path.  
- **Untested:** Whether other tools (e.g., `aggregate`, `map_lines`) could indirectly enable `store_expanded` in different configurations is unresolved. This example does not exclude such possibilities.  

**Unresolved Cases:**  
- The role of `expand_account` and `expand_period` in this workflow remains unexplained by the evidence. They may be part of a broader process or redundant in this specific case.  
- No evidence addresses whether `store_expanded` could be achieved via partial expansions or other tool combinations.  

**Trajectory Reference:**  
- **R03** confirms that `expand_store` is a valid and efficient step for achieving `store_expanded` when it is the required output.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule:**  
When the required output is `dictionary_attached` and the worksheet lacks it, use `load_dictionary` to attach the account dictionary. This action completes the task with minimal calls (1 call for `load_dictionary`, 1 for `publish`).

**Applicability:**  
- **Observations:** In trajectory R04, `load_dictionary` successfully produced `dictionary_attached`, which was the sole required output. Inspection confirmed the absence of `dictionary_attached` initially and its presence afterward.  
- **Dependencies:** No prerequisites (e.g., `account_index` or `base_worksheet`) are required for `load_dictionary` in this context.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `index_accounts` or another tool indirectly enable `dictionary_attached`? (Unlikely, as `load_dictionary` is explicitly designed for this purpose.)  
- **Evidence-Ruled-Out Cases:** Tools like `expand_account`, `map_lines`, or `aggregate` are irrelevant here, as they do not produce `dictionary_attached`.  

**Alternative Explanations Preserved:**  
- The task might require additional steps if the dictionary is conditional on other data (e.g., `account_index`). However, the trajectory shows `dictionary_attached` was achieved without such dependencies.  

**Trajectory Cited:** R04 (steps 2–4).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Reporting-line Assignment Workflow

**Supported Rule**:  
When the required output is `mapped_rows` (assigning reporting lines to postings), the necessary steps are:  
1. **Load the account dictionary** (`load_dictionary`) to enable mapping.  
2. **Expand the store group** (`expand_store`) to expose `source_rows` (prerequisite for `map_lines`).  
3. **Map lines** (`map_lines`) to generate `mapped_rows`.  
4. **Publish** once `mapped_rows` is available.  

**Applicability**:  
This sequence applies when:  
- `source_rows` are not preloaded (requires `expand_store`).  
- The account dictionary is not already attached (requires `load_dictionary`).  
- No aggregation or account indexing is needed (as seen in this trajectory).  

**Unresolved Cases**:  
- **Untested possibilities**: Whether `expand_account` or `index_accounts` could be omitted if their outputs are already present in `starting_stock` (as in this case).  
- **Ruled-out possibilities**: Aggregation (`aggregate`) is unnecessary here, as the deliverable does not require `store_totals`.  

**Evidence**:  
- Trajectory R05 successfully used `load_dictionary` → `expand_store` → `map_lines` → `publish` (4 steps, optimal).  
- `source_rows` were missing initially but became available after `expand_store`.  
- `mapped_rows` was the sole required output, confirmed by `publish` acceptance.  

**Alternative Explanations**:  
- If `source_rows` were preloaded (e.g., via prior `expand_store` in `starting_stock`), `expand_store` could be skipped.  
- If the dictionary were already attached, `load_dictionary` would be redundant.  

**Note**: A single trajectory cannot generalize to all cases (e.g., scenarios requiring `aggregate` or `index_accounts`).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill:  
**To deliver `mapped_rows` for reporting-line detail, perform `index_accounts`, `load_dictionary`, and `map_lines` in sequence, then publish.**  

#### Observations from Trajectory R06:  
- The required output `mapped_rows` was achieved via `map_lines` after prerequisites `account_index` (from `index_accounts`) and `dictionary_attached` (from `load_dictionary`) were completed.  
- Publishing succeeded immediately after `map_lines`, confirming the deliverable was met.  
- Work units and calls were minimized (4 total calls), aligning with the "fewest calls" objective.  

#### Untested Possibilities vs. Ruled-Out Cases:  
- **Untested**: Alternative sequences (e.g., reordering `load_dictionary` and `index_accounts`) or skipping expansions (e.g., `expand_account`, `expand_period`) if they are not prerequisites.  
- **Ruled Out**: Applying `aggregate` or `expand_store` prematurely (not needed for `mapped_rows`).  

#### Applicability and Limitations:  
- This rule applies when the deliverable explicitly requires `mapped_rows` and the worksheet lacks `account_index` or `dictionary_attached`.  
- A single trajectory cannot confirm universality; other cases might require different steps (e.g., if `dictionary_attached` is already present).  

#### Unresolved Cases:  
- Whether `index_accounts` and `load_dictionary` are strictly required if the supplier’s batch already includes indexed accounts or a preloaded dictionary.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Store Total Generation Workflow

**Supported Rule:**  
When the required output is `store_totals` and the starting_stock includes `account_expanded`, `period_expanded`, `store_expanded`, `source_rows`, and `account_index`, the necessary steps are:  
1. **Load dictionary** (`load_dictionary`) to attach the account dictionary.  
2. **Map lines** (`map_lines`) to assign reporting lines to postings.  
3. **Aggregate** (`aggregate`) to produce `store_totals`.  
4. **Publish** (`publish`) to submit the deliverable.  

**Applicability:**  
This sequence succeeded in trajectory **R07** with 4 optimal calls, leveraging pre-existing expansions and avoiding redundant operations like `expand_account` or `index_accounts`. The evidence confirms that `load_dictionary` is required to prepare data for `map_lines`, and `aggregate` directly fulfills the deliverable.  

**Unresolved Cases:**  
- **Untested possibilities:** Whether `load_dictionary` is always required if `account_index` is present (trajectory R07 assumes it is).  
- **Alternative paths:** If `account_expanded` or `source_rows` were missing from starting_stock, expansions or prerequisite steps might be necessary.  

**Evidence Rules Out:**  
- Redundant expansions (`expand_account`, `expand_period`, `expand_store`) in this context, as their outputs were already in starting_stock.  
- Direct publication without `aggregate`, as `store_totals` was not present initially.  

**Caveat:**  
A single example cannot confirm universal rules. This workflow assumes starting_stock completeness and may not generalize to cases with missing prerequisites.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Store Expansion for Source Rows

**Observed Rule**:  
When the required deliverable is `source_rows`, expanding the store group (`expand_store`) is a valid step that generates the necessary output. In trajectory **R08**, this action was followed by the appearance of `source_rows` in available outputs, enabling successful publication.

**Applicability**:  
This applies when `source_rows` is explicitly required, and the worksheet lacks it initially (as in R08's `initially_missing_outputs`). The expansion of store groups appears critical for unlocking source-level data in this context.

**Unresolved Cases**:  
- **Untested Possibilities**: Could `source_rows` also be generated via alternative paths (e.g., combining `expand_account` + `expand_period`)? This trajectory does not test such combinations.  
- **Evidence-Ruled-Out Cases**: Expanding account (`expand_account`) or period (`expand_period`) alone did not produce `source_rows` in R08, suggesting these steps are insufficient for this deliverable. However, they may still be necessary for other outputs (e.g., `account_expanded` or `period_expanded`).  

**Alternative Explanations**:  
The supplier’s batch might precompute `source_rows` under certain conditions, but R08’s initial state explicitly listed `source_rows` as missing, requiring active processing.  

**Caveat**:  
This rule is provisional. A single trajectory cannot confirm that `expand_store` is *always* required for `source_rows` or that other steps are *never* relevant. Further testing is needed to validate broader dependencies.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Account Index Generation Workflow

**Established Rule**:  
When the required output is `account_index`, and `source_rows` are not already available in the worksheet, **expand_store** must be executed first to generate `source_rows`, followed by **index_accounts** to produce the `account_index`. This sequence was validated in trajectory R09, where `source_rows` were absent from the initial `starting_stock`, necessitating `expand_store` before `index_accounts` could succeed.

**Observations**:  
- Trajectory R09 confirmed that `index_accounts` requires `source_rows` as a prerequisite (not present in `starting_stock`).  
- The `expand_store` operation unlocked `source_rows`, enabling `index_accounts` to complete successfully.  
- Publication succeeded after fulfilling the `account_index` requirement, demonstrating the correctness of this sequence.

**Untested Possibilities**:  
- Alternative methods to obtain `source_rows` (e.g., via `expand_account` or `expand_period`) were not explored in this case.  
- Whether `index_accounts` could bypass `source_rows` if derived from other outputs (e.g., `mapped_rows` or `store_expanded`) remains untested.  

**Limitations**:  
- A single trajectory cannot confirm this as an *always* applicable rule. Other workflows might require different prerequisites or tool sequences.  
- The necessity of `inspect` to identify missing prerequisites (e.g., `source_rows`) was not explicitly tested here.  

**Applicability**:  
This rule applies to tasks where `account_index` is the target output and `source_rows` are not preloaded. Future tasks should first check for `source_rows` availability (via `inspect`) and use `expand_store` if needed.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Reporting Line Assignment Workflow

**Supported Rules:**  
- To deliver original postings with reporting lines assigned (`mapped_rows`), **expand_period**, **load_dictionary**, **expand_store**, and **map_lines** must be executed in sequence.  
- **load_dictionary** is required to attach the account dictionary before mapping.  
- **expand_store** unlocks `source_rows`, a prerequisite for **map_lines**.  
- **expand_period** and **expand_store** are necessary to resolve grouping keys for later aggregation (if needed).  

**Applicability:**  
- This sequence applies when the work order targets `mapped_rows` and the starting stock includes `account_expanded`/`account_index` (no need to expand accounts).  
- **publish** is valid only after `mapped_rows` is available.  

**Unresolved Cases:**  
- No evidence confirms whether **expand_period** is strictly necessary or if **expand_store** alone suffices for `source_rows`.  
- Alternative paths (e.g., reordering expansions) are untested.  

**Cited Trajectory:**  
- **R10** successfully used this sequence with 5 calls (optimal).  
- Observations: `source_rows` emerged after **expand_store**, and `mapped_rows` was produced directly by **map_lines**.  

**Untested Possibilities:**  
- Could **load_dictionary** be deferred until after **map_lines**?  
- Might **aggregate** be bypassed if `store_totals` are not required?  

**Evidence-Ruled-Out Cases:**  
- Redundant calls to **expand_account** (already in starting stock) would void the candidate.  
- Applying **map_lines** before **expand_store** would fail due to missing `source_rows`.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Period Expansion Prerequisites

**Observations:**
- In trajectory R11, attempting `expand_period` immediately after `load_dictionary` caused a candidate void, ending the order. The available outputs at that step were only `base_worksheet`, `account_index`, and `dictionary_attached`—none of which directly enable period expansion.
- The required output `period_expanded` was never generated, and the task failed despite completing 3 steps (inspect, index_accounts, load_dictionary).

**Supported Rules:**
- **Prerequisite Dependency:** `expand_period` likely requires intermediate outputs (e.g., `source_rows` or `mapped_rows`) to be present before execution. These were absent in R11, as no mapping or aggregation steps were performed.
- **Order Sensitivity:** The listed tool order includes `expand_period` before `map_lines` and `aggregate`, but the failure suggests that period expansion cannot proceed without prior data preparation steps.

**Unresolved Cases:**
- It is unclear whether `expand_period` depends on `map_lines` or `aggregate` explicitly, or if other outputs (e.g., `store_expanded`) are required. The evidence only confirms that the current sequence in R11 was invalid.

**Alternative Explanations:**
- The failure might stem from missing `source_rows` (required for mapping) or an unmet dependency on `dictionary_attached` being improperly formatted. However, the evidence does not rule out these possibilities definitively.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Precondition

**Observed Rule**:  
Attaching the account dictionary (`load_dictionary`) requires the `account_index` output to be present. This is inferred from the trajectory where `load_dictionary` caused a void due to a missing prerequisite, and `account_index` was not among the initial available outputs.

**Applicability**:  
- **Required**: Before using `load_dictionary`, ensure `account_index` is generated via `index_accounts`.  
- **Context**: The starting_stock included `account_expanded` but not `account_index`, which was likely necessary for mapping dictionary entries to worksheet data.  

**Unresolved Cases**:  
- **Untested**: Whether `expand_account` (to generate `account_expanded`) is sufficient to enable `load_dictionary` without `index_accounts`. The trajectory did not test this path.  
- **Evidence Rules Out**: Using `load_dictionary` directly without `account_index` (as attempted in R12).  

**Alternative Explanations**:  
- The `account_expanded` output might implicitly provide indexing data, but this was not validated in the trajectory.  
- The failure in R12 could also stem from insufficient work units, but the terminal observation shows 4 work units remained, ruling this out.  

**Trajectory Reference**:  
- **R12**: `load_dictionary` failed with a void after 3 steps, confirming the missing `account_index` as a critical dependency.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Store Expansion Dependencies

**Supported Rules**  
- **Observations**: In trajectory R13, attempting `expand_store` after `expand_account` resulted in a voided candidate. The available outputs after `expand_account` included `account_expanded`, but `store_expanded` was not achieved. This suggests that `expand_store` may require prerequisites not satisfied by prior steps (e.g., `expand_period` or `load_dictionary`) or may need to precede `expand_account`.  
- **Applicability**: To achieve `store_expanded`, ensure all exposed groups (e.g., `period_expanded`) are processed before `expand_store`, or verify that `load_dictionary` is applied if the account dictionary is required for store expansion.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled Out**: Directly calling `expand_store` after `expand_account` without additional steps (e.g., `expand_period`, `load_dictionary`) may fail in this context.  
- **Untested**: Whether `expand_store` could succeed if called first (before `expand_account`) or if `expand_period` is applied prior to `expand_store`.  

**Alternative Explanations**  
- The failure may stem from missing prerequisites (e.g., unattached dictionary or unindexed accounts) rather than the order of `expand_account` and `expand_store`.  

**Citations**  
- Trajectory R13: `expand_store` voided the candidate after `expand_account`, with available outputs `[account_expanded, account_index, base_worksheet]` (step 4).
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: `load_dictionary` must precede `index_accounts`

**Observations:**  
- In trajectory R14, applying `index_accounts` without first attaching the dictionary (`load_dictionary`) caused an irreversible failure (`candidate_void`).  
- The `index_accounts` tool's description requires linking source accounts to supplier record keys, which likely depends on the dictionary being attached for mapping.  
- The `load_dictionary` tool is not in the `starting_stock`, so it must be explicitly called before `index_accounts`.

**Applicability:**  
- **Required prerequisite:** `load_dictionary` must be applied before `index_accounts` to avoid voiding the candidate.  
- **Unresolved cases:** Whether `index_accounts` alone suffices for the deliverable (source_rows) or if further steps (e.g., `map_lines`) are required.  

**Untested Possibility:**  
- If `load_dictionary` is called first, followed by `expand_account` and `index_accounts`, the `index_accounts` step might succeed, enabling subsequent mapping or aggregation.  

**Evidence Rules Out:**  
- Applying `index_accounts` without `load_dictionary` is invalid, as shown by the void in R14.  

**Alternative Explanations:**  
- The failure in R14 might also depend on untested dependencies (e.g., `expand_account` state), but the dictionary prerequisite is confirmed by the irreversible failure.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Prerequisite Validation for Mapping  
**Rule:** The `map_lines` tool requires `source_rows` as a prerequisite. Attempting to apply `map_lines` without `source_rows` voids the candidate and ends the order.  

**Applicability:**  
- Observed in trajectory **R15** (step 4): The agent applied `map_lines` without `source_rows` in the available outputs, triggering a void.  
- The `source_rows` were listed as "initially_missing_outputs" in the work order setup.  

**Untested Possibility vs. Evidence-Ruled-Out Cases:**  
- **Ruled Out:** Direct application of `map_lines` without `source_rows` is invalid (confirmed by R15's failure).  
- **Untested:** Whether `expand_store` (which produces `store_expanded`) or another expansion tool could generate `source_rows` as an intermediate step. The trajectory did not attempt this.  

**Alternative Explanations Preserved:**  
- The absence of `source_rows` might stem from unperformed expansions (e.g., `expand_store` not called). Future tasks should verify if expansions are required to unlock `source_rows` before mapping.  

**Key Takeaway:** Always inspect available outputs for `source_rows` before invoking `map_lines`. If missing, consider prerequisite expansions.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Load Dictionary Before Mapping Lines

**Observations:**
- In trajectory **R16**, the steps `expand_store` and `index_accounts` were successfully applied, producing `source_rows` and `account_index`.
- The attempt to execute `map_lines` resulted in **candidate_void** and terminated the order. This suggests that `map_lines` had a missing prerequisite, likely related to the absence of `dictionary_attached` (which is produced by `load_dictionary`).

**Established Rules:**
- `map_lines` requires the account dictionary to be attached (`dictionary_attached`) to function correctly. The failure to load the dictionary before mapping lines caused the void.
- `expand_store` and `index_accounts` are valid early steps when `source_rows` and `account_index` are needed but not yet present.

**Untested Possibility:**
- Whether `map_lines` could succeed if `load_dictionary` were executed **before** `map_lines` (instead of being omitted entirely). This remains untested in the trajectory.

**Unresolved Cases:**
- The exact dependency between `load_dictionary` and `map_lines` is not explicitly documented in the tool descriptions. While the evidence implies a dependency, it is not definitively confirmed by the provided interface.

**Applicability:**
- For future tasks requiring `map_lines`, prioritize loading the dictionary (`load_dictionary`) before attempting to map lines. This aligns with the observed failure in R16 and avoids voiding the candidate.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Mapping Precedence for Reporting-Line Detail

**Supported Rule**:  
When the required deliverable is `mapped_rows` (assigning reporting lines to source accounts), the `map_lines` tool must be executed **before** any aggregation operations. This ensures the prerequisite `mapped_rows` output is available for downstream processing.

**Applicability**:  
- Observed in trajectory **R17**: The attempt to use `aggregate` (which requires `mapped_rows` as input) failed because `mapped_rows` was never generated. The required output `mapped_rows` was missing despite the availability of `source_rows` and `account_index` (prerequisites for `map_lines`).  
- The `load_dictionary` step (producing `dictionary_attached`) was correctly executed but did not trigger `map_lines`, which was necessary to satisfy the deliverable.

**Unresolved Cases**:  
- Alternative paths involving `expand_account`/`expand_store` were not tested. The trajectory does not confirm whether these expansions are required for `map_lines` or if the existing `account_expanded`/`store_expanded` outputs suffice.  
- The `index_accounts` output was present in starting_stock, but its role in enabling `map_lines` was not validated in this case.

**Evidence-Ruled-Out Possibility**:  
Using `aggregate` directly to fulfill a `mapped_rows` deliverable is invalid. The tool's failure in R17 confirms that `aggregate` (producing `store_totals`) is irrelevant to the target output and cannot substitute for `map_lines`.

**Preserved Alternatives**:  
- The order of `load_dictionary` and `index_accounts` may be flexible if both are prerequisites for `map_lines`.  
- The necessity of expansions (`expand_account`, etc.) remains unproven, as the existing `account_expanded`/`store_expanded` outputs were already present.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Expand Store Group for Store Key Materialization

**Supported Rule**:  
To fulfill a work order requiring `store_expanded`, the `expand_store` tool must be applied to open the exposed store group. This directly generates the required output `store_expanded` and satisfies the deliverable.

**Applicability**:  
- **Ruled Out**: Expanding account (`expand_account`) or period (`expand_period`) groups alone does not produce `store_expanded` (as seen in trajectory R18, where these steps failed to meet the deliverable).  
- **Untested Alternative**: Whether `expand_store` could have succeeded if applied directly, bypassing unrelated expansions (e.g., account/period). The evidence does not rule this out, as R18 did not attempt it.  

**Unresolved Cases**:  
- Whether `expand_store` requires prerequisites (e.g., `dictionary_attached` or `account_index`) not explicitly tested in this trajectory.  
- Whether partial expansions (e.g., `expand_account` + `expand_store`) could coexist without conflict.  

**Citation**:  
Trajectory R18 demonstrates that `expand_account` and `expand_period` do not fulfill the `store_expanded` requirement, but the necessity of `expand_store` remains untested.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule**:  
When the target deliverable requires `dictionary_attached`, the `load_dictionary` tool **must** be used. This is the only tool that produces the required output.  

**Applicability**:  
- Observed in trajectory **R19** where the task was to "Hand off the worksheet with the correct account dictionary attached."  
- The `load_dictionary` tool was **not** called, and the publication failed, confirming that `dictionary_attached` was missing.  
- Other tools like `expand_store` (which produced `source_rows`) are irrelevant to dictionary attachment.  

**Unresolved Cases**:  
- No evidence confirms whether `load_dictionary` would succeed if called (e.g., whether prerequisites like a dictionary file were present).  
- The trajectory does not test alternative paths (e.g., calling `load_dictionary` first).  

**Evidence-Ruled-Out Possibilities**:  
- Using `expand_account`, `expand_period`, or `expand_store` to fulfill a `dictionary_attached` requirement is invalid. These tools only expose groups, not attach dictionaries.  

**Alternative Explanations**:  
- The failure in R19 could stem from missing prerequisites for `load_dictionary` (e.g., no dictionary file supplied), but this is untested.  
- The task might require prior steps (e.g., `index_accounts`) before `load_dictionary`, but this is not confirmed.  

**Key Takeaway**:  
Always prioritize `load_dictionary` for dictionary attachment tasks. Avoid expansion tools for this purpose.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Store Expansion for Source Rows

**Established Observations:**  
- Expanding the store group (`expand_store`) is necessary to unlock `source_rows` (Trajectory R20, Step 3). This output is critical for fulfilling the deliverable of "one original posting per row with its period, store, source account, and signed amount."  
- The presence of `source_rows` alone does not guarantee publication success, as the final submission in R20 failed despite its availability (Terminal Outcome: `correct_submission`: false).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:**  
  - The `map_lines` and `aggregate` steps (Steps 4–5) are not strictly required for the deliverable, as the target explicitly requests `source_rows`, not `mapped_rows` or `store_totals`. Their execution may have consumed unnecessary work units.  
  - The `load_dictionary` step (Step 1) is unrelated to the deliverable, as the task does not require dictionary attachment for publication.  

- **Untested Possibilities:**  
  - The failure to publish might stem from incomplete or incorrectly formatted `source_rows` (e.g., missing period/store data), even though the expansion step made them available.  
  - Additional prerequisites (e.g., `account_index` or `period_expanded`) might implicitly affect the validity of `source_rows`, though they were present in the worksheet.  

**Alternative Explanations:**  
- The deliverable might require both `source_rows` and `mapped_rows` (as `map_lines` produces), even though the task description does not explicitly state this.  
- The publication rejection could be due to a missing resource (e.g., insufficient work units or unmet legal constraints), though the terminal state does not clarify this.  

**Applicability:**  
This skill applies to tasks where `source_rows` is the required output. However, it does not confirm whether post-expansion validation (e.g., data completeness) or additional processing steps are needed for successful publication.  

**Citations:**  
- Trajectory R20: `expand_store` → `source_rows` becomes available (Step 3).  
- Terminal Outcome: `correct_submission`: false despite `source_rows` being present.
</trajectory_skill>