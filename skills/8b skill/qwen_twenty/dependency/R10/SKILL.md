<trajectory_skill id="R01">


### Provisional Skill: Direct Store Expansion for Target Output  
**Supported Rule**: If the required output is `store_expanded`, expanding the store group directly (`expand_store`) is sufficient to satisfy the deliverable, bypassing intermediate steps like account or period expansion.  
**Applicability**: Valid when the target explicitly requires `store_expanded` and no additional grouping or mapping operations are needed.  
**Observations**:  
- Trajectory **R01** demonstrates that `expand_store` alone produces `store_expanded`, which meets the work order's requirement.  
- The publication step was accepted immediately after `store_expanded` became available, confirming it as the necessary output.  
- The trajectory avoids unnecessary operations (e.g., `map_lines`, `aggregate`) that are irrelevant to the target.  

**Unresolved Cases**:  
- **Alternative Path**: If the target required aggregated store data (`store_totals`), `expand_store` would not suffice, necessitating `aggregate` afterward.  
- **Dependency Conflicts**: If `store_expanded` depended on prior steps (e.g., `load_dictionary`), this rule would not apply.  

**Caveat**: This rule is instance-specific; a single trajectory cannot confirm universal applicability. Other workflows may require additional steps based on contextual dependencies.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Period Expansion for Required Output  
**Supported Rule**: Expanding the period group (`expand_period`) directly produces the required output `period_expanded`, which satisfies the work order's target.  
**Applicability**: This rule applies when the deliverable explicitly requires `period_expanded` and no other grouping expansions (e.g., `store_expanded`) are needed.  
**Observations**:  
- Trajectory **R02** confirms that `expand_period` (Step 3) generates `period_expanded`, which is the sole required output.  
- The terminal outcome (`task_success`: true) validates that `period_expanded` meets the deliverable criteria.  
- The sequence of expanding `store_expanded` (Step 2) first is unnecessary for achieving the target, as `period_expanded` is produced independently.  

**Unresolved Cases**:  
- **Untested Possibility**: Expanding multiple groups (e.g., `store_expanded` and `period_expanded`) might be redundant but does not invalidate the deliverable.  
- **Evidence Rules Out**: No other tool (e.g., `aggregate`, `map_lines`) produces `period_expanded`, making `expand_period` the sole pathway.  

**Alternative Explanations**:  
- The order of expansions (e.g., `store` before `period`) may not affect the final output, as `period_expanded` is standalone.  
- The `inspect` step (Step 1) ensures prerequisites (e.g., `dictionary_attached`) are met, but this is not directly tied to the period expansion.  

**Caveat**: A single trajectory (R02) cannot confirm whether `expand_period` is always sufficient. Other workflows might require additional steps, but this instance confirms its validity.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill:  
**When the required output is `account_expanded`, the `expand_account` tool must be applied to generate it.**  

### Observations:  
- The trajectory (R03) demonstrates that `expand_account` directly produces `account_expanded` (step 3), which is the required output for the deliverable.  
- The sequence of expanding `store`, `period`, and `account` groups (steps 1–3) aligns with the need to open outermost groups before accessing nested data.  
- Publishing succeeds after `account_expanded` is available (step 4), confirming it meets the target.  

### Untested Possibilities:  
- **Alternative order of expansions**: Could `expand_period` or `expand_store` be omitted? The evidence does not rule this out, as the trajectory’s success does not depend on these steps for the final output.  
- **Dependency on other tools**: Could `load_dictionary` or `map_lines` be required before `expand_account`? The trajectory does not include such steps, but the required output (`account_expanded`) is achieved without them, leaving this unresolved.  

### Resolved Cases:  
- **`expand_account` is necessary**: The evidence explicitly rules out skipping this step, as `account_expanded` is the required output and its absence would prevent publication.  
- **Single-step sufficiency**: The trajectory shows that `expand_account` alone (without prior expansions) could suffice if the worksheet’s structure already includes the account group.  

### Applicability:  
This rule applies when the deliverable explicitly requires `account_expanded` and no other grouping dependencies are explicitly stated. It does **not** apply to cases requiring aggregated totals (`store_totals`) or mapped rows (`mapped_rows`).  

### Citation:  
Trajectory R03 confirms `expand_account` produces `account_expanded` and enables successful publication.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Direct Indexing with Pre-Attached Dictionary**

**Supported Rules:**  
1. **If** the `dictionary_attached` output is present in starting_stock, **then** call `index_accounts` to generate `account_index` without requiring additional expansions (e.g., `expand_account`, `expand_period`, etc.).  
2. **Once** `account_index` is produced, **publish** the worksheet to fulfill the deliverable, as the required output is directly achievable.  

**Applicability:**  
This rule applies when the task requires linking source accounts to supplier records (e.g., "Account index handoff") and the dictionary is already attached. It avoids unnecessary steps like expanding groups or redundant inspections.  

**Unresolved Cases:**  
- **Untested Possibility:** Could additional expansions (e.g., `expand_store`) be required in scenarios where grouping keys (store, period) are explicitly needed for indexing?  
- **Evidence Rules Out:** Expansions are not needed here, as `index_accounts` succeeds directly with `dictionary_attached`.  

**Observations from Trajectory R04:**  
- The `dictionary_attached` output was available initially, enabling `index_accounts` to produce `account_index` in one step.  
- Publishing succeeded immediately after, confirming `account_index` met the deliverable.  
- Extra `inspect` steps were used but did not affect the outcome, suggesting they are optional for validation.  

**Note:** This skill assumes the dictionary is pre-attached. If missing, `load_dictionary` would be required first, but this case does not involve that step.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Mapping with Account Index and Expansion  
**Rule:** To produce `mapped_rows` for reporting-line detail, first execute `index_accounts` to create `account_index`, then `expand_account` to generate `account_expanded`, followed by `map_lines`. Publish once `mapped_rows` is available.  

**Applicability:**  
- **Required:** `index_accounts` and `expand_account` are mandatory prerequisites for `map_lines` in this context.  
- **Supported by Observations:** Trajectory R05 confirms that this sequence (steps 1–3) successfully generates `mapped_rows` without voiding the candidate.  
- **Starting Stock:** Pre-existing `period_expanded` and `store_expanded` (from `starting_stock`) may obviate the need for `expand_period`/`expand_store` in this case.  

**Unresolved Cases:**  
- **Alternative Paths:** Could `map_lines` operate without `expand_account` if `account_index` alone suffices? The evidence does not rule this out, as `account_expanded` was not explicitly required for `map_lines` in this instance.  
- **Dependency Scope:** The necessity of `expand_account` depends on whether the `account_index` requires expanded account groups for mapping.  

**Excluded Possibility:**  
- **Voiding Risk:** Applying `index_accounts` or `expand_account` after the candidate is voided (e.g., via prior processing) would fail, as per the irreversible failure rule.  

**Caveat:** This sequence is validated for the given trajectory but does not establish a universal rule. Other workflows may vary based on starting stock or target requirements.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Sequential Processing for Reporting-Line Assignment  
**Supported Rules**:  
1. **Dependency Chain**: `load_dictionary` → `index_accounts` → `map_lines` → `publish` is required to produce `mapped_rows` for the deliverable.  
2. **Prerequisite Validation**: Tools must be applied in sequence to ensure outputs like `account_index` and `dictionary_attached` are available before `map_lines`.  
3. **Optimal Call Efficiency**: The minimal call count (4) is achieved by avoiding redundant operations and reusing supplied outputs (`account_expanded`, `period_expanded`, etc.).  

**Applicability**:  
- Valid for work orders requiring `mapped_rows` as the deliverable, where `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`) are preloaded.  
- Assumes the supplier’s batch includes a valid account dictionary and no irrecoverable failures (e.g., missing prerequisites).  

**Unresolved Cases**:  
- **Alternative Order**: If `expand_store` or `aggregate` were needed, their placement would depend on the deliverable’s grouping requirements.  
- **Irreversible Failures**: If a step fails (e.g., `index_accounts` without `dictionary_attached`), the order voids the candidate, requiring restarts.  

**Cited Evidence**:  
- Trajectory `R06` demonstrates the sequence achieving `mapped_rows` in 4 calls, validated by `publication_accepted` (terminal `task_success`).  
- Observations confirm irreversible success without voids, supporting the dependency chain’s reliability in this context.  

**Limitation**:  
This sequence is specific to the "Reporting-line detail" deliverable and preloaded expanded groups. It does not generalize to deliverables requiring `store_totals` or unexpanded groups.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill:  
**Sequence of Operations for Generating Store Totals**  
- **Rule**: To produce `store_totals` (required output), first execute `index_accounts` to create `account_index`, then `map_lines` to generate `mapped_rows`, followed by `aggregate` to derive `store_totals`. Finally, use `publish` to submit the worksheet.  
- **Applicability**: Valid when `starting_stock` includes `source_rows`, `dictionary_attached`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`). This sequence avoids redundant steps and ensures prerequisites are met.  
- **Unresolved Cases**:  
  - **Untested Possibility**: Using `expand_store` or `load_dictionary` might be required in scenarios where expanded groups or dictionaries are missing from `starting_stock`.  
  - **Evidence Rules Out**: Tools like `inspect` or `expand_account` are unnecessary here, as the trajectory succeeded without them, implying their absence does not hinder the process.  
- **Caveat**: This sequence is optimal for the given trajectory but does not guarantee success in all cases (e.g., if additional preprocessing steps are required).  

**Cited Evidence**: Trajectory `R07` demonstrates this sequence achieving `store_totals` with 4 calls, validated by `terminal.task_success: true` and `process_score: 1.0`.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Sequential Expansion for Source Rows

**Supported Rule:**  
To deliver `source_rows` for the target "Deliver one original posting per row with its period, store, source account and signed amount," expand the groups in the order **store → period → account**, then publish. This sequence ensures the necessary outputs (`store_expanded`, `period_expanded`, `account_expanded`) are available to generate `source_rows`.

**Applicability:**  
This rule applies when the starting stock includes `account_index` and `dictionary_attached`, and the required outputs (`source_rows`) are initially missing. The order of expansion aligns with the dependencies implied by the target deliverable (period, store, and source account details).

**Unresolved Cases:**  
- **Alternative Paths:** Other expansion orders (e.g., period → store → account) might also work, but this trajectory validates the specific sequence.  
- **Tool Omission:** The tool `map_lines` was not used here, but it could be required in other scenarios if mapping is needed to derive `source_rows` from raw data.  
- **Generalization:** This sequence may not apply to all work orders, as dependencies could vary based on the dataset or deliverable requirements.

**Observations from Trajectory R08:**  
- Expanding `store`, `period`, and `account` in sequence produced the required outputs (`store_expanded`, `period_expanded`, `account_expanded`) and enabled `source_rows` to be available for publication.  
- Publishing after these expansions was accepted, confirming the sequence fulfilled the deliverable.  

**Caveats:**  
- A single successful trajectory does not establish an "always" rule. Other configurations might require different steps (e.g., `map_lines` or `load_dictionary` if not pre-supplied).  
- The evidence rules out the need for `map_lines` in this case, but its necessity depends on the presence of unprocessed source data.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment via `load_dictionary`

**Supported Rule**:  
When the required output is `dictionary_attached`, the correct action is to invoke the `load_dictionary` tool. This step directly produces the required output and is sufficient to meet the deliverable, provided no prerequisites are missing.

**Applicability**:  
This rule applies to work orders where the target explicitly requires `dictionary_attached` as the final output. It assumes the necessary preconditions (e.g., existing worksheet structure) are already satisfied by the starting stock or prior steps.

**Observations**:  
- In trajectory **R09**, `load_dictionary` was executed in step 3, producing `dictionary_attached` and enabling successful publication.  
- The tool’s output (`dictionary_attached`) was the sole required deliverable, and the task succeeded without needing further processing.  
- The prior step (`expand_account`) was unnecessary for achieving the required output, as the dictionary could be attached independently.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `load_dictionary` require prior expansions (e.g., `account_expanded`) to function? The evidence does not confirm or deny this, as the trajectory included `expand_account` but it was not a prerequisite for `load_dictionary` in this instance.  
- **Alternative Explanation**: The `expand_account` step might have been part of a broader process (e.g., preparing the worksheet for other operations), but it was not required for the dictionary attachment itself.  

**Conclusion**:  
The trajectory confirms that `load_dictionary` is sufficient to achieve the required output in this context. However, the role of other steps (e.g., `expand_account`) remains ambiguous and requires further testing.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**Mapping Requires Prerequisites**  
To produce `mapped_rows`, the following steps must be completed in sequence:  
1. Expand period and account groups (`expand_period`, `expand_account`).  
2. Build the account index (`index_accounts`).  
3. Map lines to assign reporting lines (`map_lines`).  
4. Publish once `mapped_rows` is available.  

**Observations**:  
- The trajectory confirms that `mapped_rows` is the required output for the deliverable, and its production depends on prior outputs (`account_index`, `account_expanded`, `period_expanded`).  
- The sequence avoids redundant operations (e.g., no unnecessary expansions or aggregations).  
- The publication step succeeds only after `mapped_rows` is present, validating the dependency chain.  

**Untested Possibilities**:  
- Alternative orderings (e.g., expanding store instead of period) might work if the target deliverable requires different grouping.  
- Skipping `index_accounts` could fail if the mapping relies on account-to-record linkage.  

**Rule Applicability**:  
This sequence is valid for deliverables requiring `mapped_rows` when `store_expanded` and `dictionary_attached` are pre-existing. However, it does not generalize to all scenarios (e.g., cases needing `store_totals` or different grouping keys).  

**Citation**:  
Trajectory `R10` (synthetic) demonstrates this workflow with 5 optimal calls, achieving publication without voiding candidates.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Period Expansion Prerequisites  
**Supported Rule**: Expanding the period group (`period_expanded`) requires prior completion of `load_dictionary` and `index_accounts` to establish data linkage and structure.  
**Applicability**: This rule applies when the target output is `period_expanded` and the worksheet lacks preconditions for grouping expansion.  
**Unresolved Cases**: The failure in trajectory R11 suggests additional dependencies (e.g., unlisted prerequisites or timing constraints) may exist. For example, the period group might require intermediate steps like `expand_store` or `map_lines` to be active before expansion.  
**Evidence**:  
- Trajectory R11 voided the candidate during `expand_period` after `load_dictionary` and `index_accounts` succeeded, indicating these steps are necessary but insufficient.  
- The error rules out executing `expand_period` without these prerequisites, but does not confirm whether other steps (e.g., `map_lines` or `expand_store`) are required.  
**Alternative Explanations**:  
1. The period group might depend on unlisted outputs (e.g., `source_rows` or `mapped_rows`) being available.  
2. The order of operations could matter: `expand_period` might need to occur after `expand_store` or `aggregate`.  
3. Resource constraints (e.g., work units) could have indirectly caused the failure, though the terminal state shows sufficient units (7 initially, 4 remaining).  

This skill is provisional and must be validated against further trajectories.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Account Expansion as a Prerequisite for Indexing**

**Supported Rules:**  
- **Rule 1:** Expanding the account group (`expand_account`) is a necessary step before attempting to build the account index (`index_accounts`).  
  - *Applicability:* Validated by the trajectory (step 3) where `expand_account` is performed prior to `index_accounts`, which failed.  
  - *Observation:* The failure of `index_accounts` (step 4) occurred after `expand_account` succeeded, suggesting that expansion alone is insufficient but required.  

**Unresolved Cases:**  
- **Rule 2:** The failure of `index_accounts` may depend on untested prerequisites (e.g., `map_lines` or `load_dictionary`).  
  - *Evidence Rules Out:* The trajectory does not include `map_lines` or `load_dictionary` before `index_accounts`, but this does not confirm they are unnecessary (as the example lacks these steps).  
  - *Alternative Explanation:* The failure could stem from missing data (e.g., unprocessed source rows) or unmet dependencies (e.g., dictionary attachment), which are not explicitly tested here.  

**Key Constraints:**  
- A single trajectory cannot establish "always" or "never" rules.  
- The sequence `expand_account` → `index_accounts` is valid in this case but may require additional steps in other contexts.  

**Citation:**  
- Trajectory `R12` (step 3: `expand_account` succeeds; step 4: `index_accounts` fails).  
- Terminal feedback confirms the task failed due to an irreversible candidate void.  

**Implication:**  
Expand account groups before indexing, but ensure all upstream steps (e.g., mapping, dictionary loading) are completed to avoid failures.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: **Account Expansion Requires Precondition Checks**

**Supported Rules:**  
- **Direct account expansion (`expand_account`)** is invalid in this context, as it leads to a `candidate_void` (trajectory R13, step 4).  
- **Precondition dependency:** Expanding non-account groups (e.g., `expand_store`) does not resolve the invalidity of `expand_account`, suggesting deeper structural constraints (e.g., nested groups or missing prerequisites).  
- **Observation:** The `expand_account` tool fails irreversibly when applied after `expand_store`, even though `store_expanded` is available. This rules out `expand_account` as a valid step for the required output `account_expanded` in this instance.  

**Unresolved Cases:**  
- **Alternative path:** The trajectory does not test expanding other groups (e.g., `period_expanded` or `store_expanded`) before `expand_account`, so it is unclear if a different order of operations could succeed.  
- **Tool interaction:** The failure of `expand_account` may depend on unobserved prerequisites (e.g., a missing `dictionary_attached` or `account_index`), but the initial `dictionary_attached` is already present.  

**Applicability:**  
This rule applies to instances where `expand_account` is attempted directly without verifying group nesting or prerequisite states. It does not establish a universal "never" rule but highlights a specific failure pattern in this trajectory.  

**Citation:**  
Trajectory R13 (step 4) demonstrates that `expand_account` results in a void, ruling out its use here. The failure is irreversible, and no alternative steps in the sequence resolve it.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: **Avoid Redundant Operations on Pre-Attached Resources**

**Supported Rules:**  
1. **Prerequisite Check:** Before applying a tool that produces an output (e.g., `load_dictionary`), inspect the `available_outputs` to confirm the output is not already present.  
   - *Applicability:* When a tool's output is listed in `starting_stock` or previously generated via other operations.  
   - *Example:* In trajectory R14, `dictionary_attached` was already in `starting_stock`, so reapplying `load_dictionary` caused a `candidate_void`.  

2. **Error Prevention:** Operations that produce outputs already present on the worksheet are irreversible and void the candidate.  
   - *Applicability:* For single-use tools (e.g., `load_dictionary`, `expand_*`) where duplication is invalid.  

**Unresolved Cases:**  
- **Untested Possibility:** If `dictionary_attached` were not in `starting_stock`, loading it might be necessary. However, this scenario is not validated in the evidence.  
- **Alternative Explanation:** The `load_dictionary` failure could stem from a tool-specific constraint (e.g., the dictionary must be loaded exactly once), but the evidence does not confirm this.  

**Observations:**  
- Trajectory R14’s failure (step 4) rules out reapplying `load_dictionary` when `dictionary_attached` is already available.  
- The initial `inspect` steps correctly identified available outputs, but the redundant operation was executed, leading to a void.  

**Recommendation:** Always prioritize inspecting `available_outputs` before applying tools that generate outputs already present on the worksheet.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Prerequisite Validation for Mapping Operations**

**Supported Rule**:  
Before applying `map_lines`, ensure `source_rows` are available. The absence of required inputs (e.g., `source_rows`) invalidates the candidate and terminates the order, as seen in trajectory R15.  

**Applicability**:  
This rule applies when `map_lines` is required to assign reporting lines, but `source_rows` are not present in `available_outputs`. It is critical in workflows where `map_lines` depends on unprocessed source data.  

**Unresolved Cases**:  
- **Alternative Dependency Chains**: The trajectory skipped `expand_account`/`expand_period` (already in `starting_stock`), but their omission might affect downstream steps.  
- **Tool Order Flexibility**: While `index_accounts` was used, other tools (e.g., `load_dictionary`) might also influence prerequisites.  
- **Error Recovery**: The failure in R15 was irreversible; future tasks might benefit from conditional checks (e.g., `inspect` before critical steps) to avoid voiding the candidate.  

**Cited Evidence**:  
- Trajectory R15: `map_lines` failed due to missing `source_rows` (step 4), leading to a voided candidate.  
- Observations confirm `source_rows` were never generated, ruling out `map_lines` as a valid step in this context.  

**Note**: This rule does not preclude other dependencies (e.g., `account_index` requiring `dictionary_attached`) but emphasizes the necessity of explicit input validation for `map_lines`.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Prerequisite Order for Mapping**

**Supported Rule:**  
To produce `mapped_rows` (required for `store_totals`), the `index_accounts` tool must be executed before `map_lines`. This ensures the batch index linking accounts to supplier records is available, which is a prerequisite for mapping reporting lines.

**Applicability:**  
This rule applies when the target deliverable requires `mapped_rows` and the `index_accounts` output is not already present. It is critical in workflows where `map_lines` depends on the account index for accurate line assignment.

**Unresolved Cases:**  
- **Alternative Prerequisites:** The failure in this trajectory might also stem from missing outputs like `source_rows` or `dictionary_attached`, but the evidence explicitly rules out `map_lines` being usable without `index_accounts`.  
- **Tool Dependencies:** The order of `expand_account`/`load_dictionary` relative to `index_accounts` remains untested here, though the current failure isolates `index_accounts` as the critical missing step.

**Observations:**  
- **Trajectory R16** failed at `map_lines` with a `candidate_void` error, despite `source_rows` and `dictionary_attached` being available. This rules out those as the root cause.  
- The absence of `account_index` (produced by `index_accounts`) in the workflow directly correlates with the failure, confirming its necessity.  

**Caveat:**  
A single example (R16) does not establish an "always" rule. Other workflows might require additional steps (e.g., `expand_period`/`expand_store`) before `index_accounts`, but this trajectory confirms `index_accounts` is mandatory for `map_lines`.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**Rule:** When the target output is `mapped_rows`, ensure `map_lines` is applied **after** `index_accounts` and `load_dictionary` (if not already present). Avoid using `aggregate` unless `store_totals` is explicitly required.  

### Observations:  
- **Tested:** The trajectory failed when `aggregate` was applied prematurely, voiding the candidate. This rules out using `aggregate` for the `mapped_rows` target.  
- **Untested:** The absence of `map_lines` in the trajectory (despite `account_index` being created) suggests alternative paths (e.g., skipping `load_dictionary` or using `expand_*` tools) might still yield `mapped_rows`, but this requires further validation.  
- **Applicability:** This rule applies to work orders requiring `mapped_rows` as the deliverable. It does **not** apply to cases needing `store_totals` or other aggregation steps.  

### Reservations:  
- The trajectory does not confirm whether `map_lines` would succeed if called after `index_accounts` and `load_dictionary`.  
- Unordered tools like `expand_account` or `expand_period` might interact with `map_lines` in ways not observed here.  

**Citation:** Trajectory `R17` (step 4) voids the candidate via `aggregate`, confirming its irrelevance to `mapped_rows`.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: **Expanding Store and Period Groups Is Necessary But Insufficient for Account Expansion**

**Supported Rules:**  
1. **Expand store and period groups** are required to unlock further processing steps (e.g., `store_expanded` and `period_expanded` become available after these operations).  
2. **Publication requires** the `account_expanded` output, which was not generated in this trajectory.  

**Applicability:**  
- This rule applies when the target deliverable explicitly requires `account_expanded` (e.g., "materializing original source account codes").  
- The sequence of expanding store/period groups is valid but incomplete, as it does not address the account group expansion needed for the final output.  

**Unresolved Cases:**  
- **Untested possibility:** Expanding the account group (`expand_account`) might be required to produce `account_expanded`, but this step was omitted in the trajectory.  
- **Evidence rules out:** Expanding store and period alone cannot satisfy the requirement for `account_expanded`, as demonstrated by the failed publication.  

**Caveats:**  
- A single trajectory cannot confirm whether `expand_account` is always necessary. Alternative explanations (e.g., dependencies on other outputs like `mapped_rows` or `store_totals`) remain plausible but untested in this case.  
- The trajectory’s failure highlights the need to verify all required outputs before publication.  

**Trajectory Reference:**  
- **R18**: Expanding store and period groups was performed, but `account_expanded` was missing, leading to a rejected publication.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Account Index Delivery Workflow

**Supported Rules:**  
1. **Index Accounts First:** The `index_accounts` tool must be executed before `publish` to generate the required `account_index` output.  
   - *Applicability:* When the target deliverable is `account_index`, and `index_accounts` is not yet applied.  
   - *Evidence:* Trajectory R19 failed to produce `account_index` before attempting `publish`, leading to a rejected submission.  

2. **Avoid Premature Publication:** `publish` should only be called after all required outputs (e.g., `account_index`, `mapped_rows`, `store_totals`) are explicitly generated.  
   - *Applicability:* When the worksheet lacks critical outputs like `account_index`.  
   - *Evidence:* R19’s early `publish` call failed because `account_index` was missing.  

**Unresolved Cases:**  
- **Dependency Order Ambiguity:** The sequence of `expand_account` vs. `index_accounts` may vary depending on grouping requirements (e.g., store/period expansion).  
- **Tool Redundancy:** Untested whether `load_dictionary` or `map_lines` is required for `index_accounts` success.  

**Alternative Explanations:**  
- The failure in R19 could also stem from missing `source_rows` (initially listed as missing), though the trajectory does not confirm this.  
- `aggregate` might be needed to finalize totals, but the task only requires `account_index`, so its absence may not invalidate the workflow.  

**Citation:** Trajectory R19 (step 4) demonstrates that `publish` without `account_index` results in rejection. This rules out a "never" rule for early publication but supports a "must" rule for completing `index_accounts` first.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **"Expand account and period groups to generate source_rows, then publish directly."**

#### **Established Observations**  
1. **Dependency Chain**:  
   - `expand_account` and `expand_period` are prerequisites for `source_rows` (available after step 3).  
   - `map_lines` and `aggregate` are not required for the deliverable, as `source_rows` is already present.  
   - The terminal outcome confirms that `source_rows` was completed (new_required_outputs_completed = 2), but publication failed due to an incorrect sequence.  

2. **Publication Rejection**:  
   - The trajectory included unnecessary steps (`map_lines`, `aggregate`) after `source_rows` was available, leading to a rejected submission. This rules out the need for those steps in this case.  

#### **Untested Possibility**  
- **Alternative Path**: Could `map_lines` or `aggregate` be required in other scenarios (e.g., if the deliverable required aggregated totals or mapped reporting lines)?  
  - **Evidence Rules Out**: In this instance, the deliverable explicitly requires "original postings per row" (implying no aggregation), and `source_rows` suffices without further processing.  

#### **Preserved Alternatives**  
- **Unresolved Case**: If the deliverable required aggregated totals (`store_totals`), `aggregate` would be necessary. However, the target specifies row-level data, making this irrelevant here.  
- **Tool Order Flexibility**: The trajectory’s tool order may not be optimal, but the skill prioritizes minimal steps (expanding groups → publishing) to avoid unnecessary resource use.  

#### **Applicability**  
- **Valid When**: The deliverable requires row-level source data (e.g., `source_rows`) and the worksheet already contains expanded groups (`store_expanded`, `dictionary_attached`).  
- **Invalid When**: Aggregation or mapping is explicitly required (e.g., for totals or reporting lines).  

#### **Citation**  
- Trajectory **R20** demonstrates that `source_rows` becomes available after `expand_account` and `expand_period`, and publication fails when additional steps are added. This supports the skill’s validity for this specific case.
</trajectory_skill>