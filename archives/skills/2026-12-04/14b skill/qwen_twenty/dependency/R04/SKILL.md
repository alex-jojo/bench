<trajectory_skill id="R01">


### Provisional Skill: Expand Store Group for Store Key Materialization

**Supported Rule**:  
If the required output is `store_expanded` (e.g., to materialize the store key on records), **expanding the store group** (`expand_store`) is sufficient to fulfill the deliverable, provided:  
- The worksheet already contains the supplier's batch (`base_worksheet` is present).  
- No prerequisites (e.g., `mapped_rows`, `account_index`) are explicitly required for the task.  

**Applicability**:  
This applies when the work order explicitly requests `store_expanded` as the target output and no further processing (e.g., aggregation, mapping) is mandated. The trajectory **R01** confirms this: after `expand_store` produced `store_expanded`, publication succeeded without additional steps.  

**Unresolved Cases**:  
- **Untested Possibility**: If the worksheet requires intermediate steps (e.g., `map_lines` or `index_accounts`) to prepare data for `expand_store`, this rule may not apply.  
- **Evidence-Ruled-Out Possibility**: The need for `aggregate` or `expand_account` is excluded here, as they were not required for the task.  

**Observations from R01**:  
- `expand_store` directly generated the required `store_expanded` output.  
- Inspection confirmed the availability of `store_expanded` before publication.  
- No work units were consumed by inspection or publication.  

**Limitation**:  
This rule is specific to this instance. A single example cannot establish an "always" rule; other tasks may require additional steps (e.g., if `source_rows` are missing or mapping is needed).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Work Order Execution

**Rule:**  
When the required output is `account_expanded`, perform the `expand_account` operation. This step generates the necessary output to fulfill the work order, as demonstrated in trajectory **R02**. The successful publication in this case followed the completion of `expand_account`, confirming its critical role.

**Applicability:**  
This rule applies to work orders where the target is to materialize original source account codes (e.g., "Account handoff" tasks). The `expand_account` operation directly produces the required `account_expanded` output, which is essential for meeting the deliverable.

**Unresolved Cases:**  
- The trajectory included an earlier `expand_store` step, which added `store_expanded` to the worksheet. However, this step **was not strictly necessary** for achieving the required `account_expanded` output. Its inclusion remains an **untested possibility**—it may have been a redundant action or a misstep, but the evidence does not rule it out as a potential dependency in other contexts.  
- No evidence confirms whether `expand_store` is a prerequisite for `expand_account` in this instance. Alternative explanations (e.g., worksheet structure requiring sequential expansions) remain plausible but unverified.

**Observations from R02:**  
- `expand_account` directly produced the required `account_expanded` output, enabling successful publication.  
- `expand_store` was performed but did not affect the outcome, suggesting it may be optional or context-dependent.  

**Conclusion:**  
Always prioritize `expand_account` when the deliverable requires `account_expanded`. Treat earlier expansions (e.g., `expand_store`) as untested possibilities unless explicitly required by the worksheet structure.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Expansion for Materialization

**Supported Rule**:  
To fulfill a work order requiring a specific expansion (e.g., `period_expanded`), apply the corresponding `expand_*` tool (e.g., `expand_period`) and publish. The trajectory shows that expanding the period group directly achieved the required output, enabling publication. 

**Applicability**:  
This applies when the target deliverable explicitly requires a group expansion (e.g., materializing a period key). The example demonstrates that the `expand_period` tool was sufficient to meet the `period_expanded` requirement, as confirmed by the successful publication.

**Unresolved Cases**:  
- **Untested Possibilities**: The trajectory does not confirm whether prior expansions (e.g., `expand_store` or `expand_account`) were strictly necessary or merely coincidental. Alternative explanations exist where fewer steps might suffice (e.g., skipping `expand_store`/`expand_account` if they are unrelated to the period expansion).  
- **Evidence-Ruled-Out Cases**: The example does not rule out scenarios where other expansions (e.g., `expand_store`) might be prerequisites for `expand_period` in different configurations. However, in this instance, the work order succeeded without explicit dependency checks on those steps.

**Citations**:  
- Trajectory R03: Steps 1–3 applied `expand_store`, `expand_account`, and `expand_period`, with `expand_period` directly producing `period_expanded` (observed in step 3).  
- Terminal success confirmed that the required output was met and publication was accepted.  

**Note**: A single example cannot establish universal dependencies. Prior expansions may be optional in some contexts, but this case does not test their omission.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule**:  
When the required output is `dictionary_attached` and the worksheet lacks this output, the `load_dictionary` tool must be applied to fulfill the deliverable. This action is sufficient for publication if no further processing steps are required.

**Applicability**:  
- **Established by observations**: In trajectory R04, `load_dictionary` was the only action needed to produce `dictionary_attached`, which was then published successfully. The initial state lacked `dictionary_attached`, and its absence was resolved by this tool.  
- **Untested possibilities**: Whether alternative tools (e.g., `index_accounts` or expansions) could indirectly enable dictionary attachment are not ruled out here but were unnecessary in this case.  
- **Ruled out**: Operations like `expand_account`, `map_lines`, or `aggregate` were irrelevant here, as their outputs (`account_expanded`, `mapped_rows`, `store_totals`) were not required for the deliverable.

**Unresolved Cases**:  
- This instance does not confirm whether `load_dictionary` is universally required for dictionary attachment across all work orders. Other scenarios might involve prerequisites (e.g., account indexing) or conflicting operations.  
- The absence of errors during `load_dictionary` does not prove it is the *only* valid approach, though it was optimal here.  

**Preserved Alternatives**:  
- If the worksheet already contained `dictionary_attached` (e.g., via prior steps), skipping `load_dictionary` might be valid.  
- Legal reordering of operations (e.g., inspecting post-load) remains permissible.  

**Cited Evidence**:  
- Trajectory R04: `load_dictionary` produced `dictionary_attached` (step 2), which was published (step 4). No other processing steps were needed.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Mapping for Reporting Lines

**Supported Rule**:  
When the deliverable requires assigning reporting lines to source accounts (`mapped_rows`), **`map_lines`** is a necessary step if `mapped_rows` is missing from the worksheet. This step depends on prerequisites like `dictionary_attached` (from `load_dictionary`) and `period_expanded` (from `expand_period`). Reusing existing outputs in `starting_stock` (e.g., `account_index`, `account_expanded`) avoids redundant processing.

**Applicability**:  
- Observed in trajectory **R05** where `map_lines` completed `mapped_rows` after `load_dictionary` and `expand_period`, enabling successful publication.  
- Confirmed that `map_lines` is required when `mapped_rows` is not in `starting_stock` and the task targets reporting-line detail.  

**Unresolved Cases**:  
- **Untested possibility**: Whether `expand_account` or `expand_store` might also be prerequisites in other configurations (not required here).  
- **Evidence rules out**: The need for `aggregate` or `index_accounts` in this specific task, as the deliverable does not require totals or supplier-record indexing.  

**Alternative Explanations**:  
- If `mapped_rows` were already present in `starting_stock`, `map_lines` would be skipped.  
- Other expansions (e.g., `expand_account`) might be required in tasks involving account-specific groupings, but this case did not necessitate them.  

**Trajectory Evidence**:  
- **R05**: `load_dictionary` → `expand_period` → `map_lines` → `publish` completed the task with 4 optimal calls.  
- `mapped_rows` was the only missing required output, resolved by `map_lines`.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Indexing and Mapping for Reporting-Line Assignment**

**Supported Rules**:  
- To deliver `mapped_rows` (reporting-line detail), **index_accounts** (to link source accounts to supplier keys) and **load_dictionary** (to attach the account dictionary) must precede **map_lines**. This sequence ensures prerequisites for assigning reporting lines are met.  
- **Publish** succeeds only when `mapped_rows` is present and no unmet dependencies exist.  

**Applicability**:  
- When the required output is `mapped_rows` and the worksheet already contains `source_rows` (as in trajectory R06), this sequence is sufficient.  
- The steps **aggregate**, **expand_account**, **expand_period**, and **expand_store** are not required here but may be relevant for deliverables involving `store_totals` or grouped data.  

**Unresolved Cases**:  
- No evidence rules out the need for expansions (e.g., `expand_store`) in scenarios where grouping keys are required for aggregation.  
- Alternative paths (e.g., reusing existing `account_expanded` without `index_accounts`) remain untested.  

**Observations from R06**:  
- Steps `index_accounts` → `load_dictionary` → `map_lines` → `publish` completed the task with 4/4 calls, confirming efficiency.  
- `mapped_rows` was validated as the terminal success condition.  

**Untested Possibility**:  
- Whether `map_lines` could bypass `load_dictionary` if the dictionary is already attached (not tested here).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Store Total Delivery Workflow

**Supported Rule**:  
When the requested deliverable is `store_totals` and the worksheet already contains `account_expanded`, `period_expanded`, `store_expanded`, and `source_rows`, the required sequence is:  
1. **Load the account dictionary** (`load_dictionary`) to attach the mapping reference.  
2. **Map source rows to reporting lines** (`map_lines`) to generate `mapped_rows`.  
3. **Aggregate grouped totals** (`aggregate`) to produce `store_totals`.  
4. **Publish** once `store_totals` is available.  

**Applicability**:  
This sequence was confirmed in trajectory **R07**, where all prerequisites (`account_expanded`, `source_rows`, etc.) were preloaded, and the steps succeeded with no conflicts. The order of operations (dictionary load → mapping → aggregation) aligns with dependencies: `map_lines` requires the dictionary, and `aggregate` depends on `mapped_rows`.  

**Unresolved Cases**:  
- **Alternative paths**: If `mapped_rows` or `store_totals` were already present (e.g., via supplier preprocessing), skipping steps 2–3 might be valid.  
- **Missing prerequisites**: If `account_expanded` or `source_rows` were absent, expansions (`expand_account`, `expand_store`) would be required first.  
- **Resource constraints**: If work units were insufficient for `map_lines` or `aggregate`, the order would fail despite correct steps.  

**Evidence**:  
- Trajectory **R07** successfully used this workflow with 4 calls (optimal).  
- Observations confirm `dictionary_attached` → `mapped_rows` → `store_totals` as required intermediates.  

**Untested Possibilities**:  
- Reordering `load_dictionary` after `map_lines` (if the dictionary is not immediately needed).  
- Using `index_accounts` to prebuild account mappings before `map_lines`.  

**Evidence-Ruled-Out Cases**:  
- Publishing before `store_totals` is generated (trajectory R07 failed if `aggregate` was skipped).  
- Applying `aggregate` without `mapped_rows` (trajectory R07’s `aggregate` step required `mapped_rows` to succeed).  

This skill assumes the initial stock includes all expansions and source data. Adjustments may be needed if those are missing.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expansion Sequence for Publication

**Supported Rule**:  
Expanding `store`, `account`, and `period` groups in sequence (expand_store → expand_account → expand_period) enables the availability of `source_rows` and other required outputs, allowing successful publication without redundant operations. This sequence was validated in trajectory **R08** (steps 1–3), where these expansions generated the necessary data for the deliverable.

**Applicability**:  
- **Required Outputs**: The work order targets `source_rows` with period, store, and account details. Expanding these groups likely populates the worksheet with the structured data needed for publication.  
- **Efficiency**: Trajectory R08 achieved the goal in **4 calls** (minimum possible), confirming that this sequence avoids unnecessary steps (e.g., no mapping or aggregation was needed here).

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not test whether expanding `period` first would also unlock `source_rows` earlier.  
- **Skipping Expansions**: It is untested whether partial expansions (e.g., skipping `account` or `store`) could suffice if the worksheet already contains sufficient data.  
- **Dependency on Initial State**: The success here relies on the supplier’s batch already containing `account_index` and `dictionary_attached`, which may not hold in other cases.

**Evidence**:  
- Trajectory **R08** confirmed that expanding `store`, `account`, and `period` groups in this order made `source_rows` available for publication (observed in step 3).  
- No conflicts or voided candidates occurred during these steps, indicating compatibility with the worksheet’s initial state.  

**Caution**:  
This rule applies only to cases where the supplier’s batch includes `account_index` and `dictionary_attached`, and where `source_rows` are not already present. Other configurations may require different steps (e.g., `map_lines` or `aggregate`).
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Account Index Generation Workflow

**Supported Rule:**  
To generate the `account_index` (required for deliverables targeting account-to-supplier mappings), **expand_period** must be executed first to unlock `source_rows`, which serves as a prerequisite for **index_accounts**. This sequence was validated in trajectory R09, where `source_rows` were absent from starting_stock and required expansion before indexing could proceed.

**Applicability:**  
- **When** the required output is `account_index` and `source_rows` are not already available in starting_stock.  
- **How** this applies: Expand period groups to expose `source_rows`, then run `index_accounts` to produce the batch index.  

**Unresolved Cases:**  
- **Untested Possibility:** If `source_rows` are already present in starting_stock (e.g., via prior supplier processing), skipping `expand_period` might be valid.  
- **Evidence-Ruled-Out Possibility:** Directly invoking `index_accounts` without `source_rows` is invalid, as observed in R09 (step 3 failed if `source_rows` were missing).  

**Observations from R09:**  
- `expand_period` (step 2) unlocked `source_rows`, enabling `index_accounts` (step 3).  
- Publication succeeded after `account_index` was generated, confirming the deliverable requirement.  

**Alternative Explanations Preserved:**  
Other methods to obtain `source_rows` (e.g., via `expand_store` or `expand_account`) are not tested here and remain plausible.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Account and Period Expansion with Dictionary Load Enables Mapping for Reporting Lines**

**Supported Rules & Applicability**  
- **Prerequisite Sequence**: To produce `mapped_rows`, first expand the account (`expand_account`) and period (`expand_period`), then load the account dictionary (`load_dictionary`). These steps ensure the necessary structural and reference data are available before mapping.  
  - *Evidence*: Trajectory R10 successfully used this sequence (steps 1–3) to unlock `source_rows` and `dictionary_attached`, enabling `map_lines` (step 4) to generate `mapped_rows`.  
- **Publication Trigger**: Once `mapped_rows` is present, `publish` completes the order.  
  - *Evidence*: R10’s step 5 confirmed `publication_accepted` after `mapped_rows` was generated.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: Alternative orders (e.g., loading the dictionary before expanding groups) are not ruled out by this evidence. The trajectory does not test whether `load_dictionary` could precede `expand_account`/`expand_period`.  
- **Ruled Out**: Applying `map_lines` without prior `expand_account`/`expand_period` or `load_dictionary` would fail due to missing prerequisites (per public instructions).  

**Unresolved Cases**  
- Dependency on `store_expanded` in starting_stock: The trajectory reused this pre-supplied output but did not test whether `expand_store` would be required if it were missing.  
- Work unit constraints: The trajectory had sufficient work units (7) to complete steps. If work units were limited, earlier steps might be skipped, but this scenario was not tested.  

**Cited Trajectory**: R10 (terminal task_success, 5/5 steps correct).  
**Key Observation**: `mapped_rows` is the deliverable, and its production depends on unlocking `source_rows` via `expand_period` and reference data via `load_dictionary`.  

**Preserved Alternatives**: Other workflows (e.g., reordering expansions or using different grouping keys in `aggregate`) remain untested but are not excluded by this evidence.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Account Expansion Prerequisites

**Supported Rule**:  
To generate `account_expanded`, the `expand_account` tool must be preceded by successful execution of `index_accounts` and `load_dictionary`. These steps ensure the account index and dictionary are attached, enabling the expansion of the account group.

**Applicability**:  
This rule applies when the worksheet requires materializing source account codes (`account_expanded`) and the `expand_account` tool is used after `index_accounts` and `load_dictionary` (as in trajectory R11). However, the failure in R11 suggests an untested possibility: **`expand_account` may also require `mapped_rows`** (via `map_lines`) as a prerequisite, which was not executed in this case.

**Unresolved Cases**:  
- **Untested Possibility**: The need for `map_lines` before `expand_account` remains unverified. The trajectory does not confirm whether `mapped_rows` is a hidden prerequisite for `expand_account`.  
- **Evidence-Ruled-Out**: Using `expand_account` without `index_accounts` or `load_dictionary` is invalid (as seen in R11, where these steps were completed but the operation still failed, indicating other missing dependencies).  

**Alternative Explanations**:  
The failure in R11 could also stem from an unexposed account group or insufficient work units, but these are not explicitly confirmed by the observations. The skill emphasizes verified prerequisites while preserving uncertainty about `map_lines`' role.  

**Cited Trajectory**: R11 (steps 2–4).
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Prerequisite Validation for Dictionary Attachment**

**Supported Rule:**  
The `load_dictionary` operation must be preceded by the completion of `index_accounts` or equivalent account linkage processing to avoid voiding the candidate. This is inferred from the failure in trajectory **R12**, where `load_dictionary` was applied immediately after expansions (`expand_account`, `expand_period`) but before any account indexing, leading to irreversible voiding.

**Applicability:**  
- **Established Conditions:**  
  - Attempting `load_dictionary` without prior account linkage (e.g., `index_accounts`) results in task failure (observed in R12).  
  - The `dictionary_attached` output is required for task success but was never generated in this trajectory.  

- **Untested Possibilities:**  
  - If `index_accounts` were executed before `load_dictionary`, the dictionary attachment might succeed (alternative explanation not ruled out by evidence).  
  - Other prerequisites (e.g., `account_expanded` or `period_expanded`) may or may not interact with `load_dictionary` in ways not observed here.  

**Unresolved Cases:**  
- The exact sequence of prerequisites for `load_dictionary` is not fully specified by the evidence.  
- No alternative path to `dictionary_attached` was tested in this trajectory.  

**Preserved Alternatives:**  
- The failure in R12 could theoretically stem from a missing dictionary file (not the process flow), though the task context implies the dictionary is supplied.  
- Other tools (e.g., `aggregate`, `map_lines`) were not tested in this case and may not directly impact dictionary attachment.  

**Trajectory Reference:**  
- **R12** demonstrates that `load_dictionary` cannot be applied in isolation without prior account linkage processing.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: **Expand Store Groups Before Period Groups**

**Supported Rules:**  
- **Observation:** In trajectory `R13`, `expand_store` succeeded (added `store_expanded` to available outputs) but `expand_period` immediately voided the candidate. This suggests that **expanding a store group is a prerequisite for period expansion** in this context.  
- **Applicability:** When the required output is `period_expanded`, ensure `store_expanded` is present first. The failure of `expand_period` after `expand_store` implies additional dependencies (e.g., `mapped_rows` or `dictionary_attached`) may be unmet.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Directly applying `expand_period` without prior `store_expanded` (or other untested prerequisites like `map_lines` or `load_dictionary`) voids the candidate.  
- **Untested:** Whether `expand_period` could succeed if preceded by `map_lines` or `load_dictionary` (not attempted in `R13`).  

**Unresolved Cases:**  
- The trajectory does not confirm if `expand_period` would succeed after completing all prerequisites (e.g., `mapped_rows`, `dictionary_attached`). Alternative explanations (e.g., missing `source_rows` or incomplete account indexing) remain plausible.  

**Citations:**  
- Trajectory `R13` shows `expand_store` (step 2) succeeded but `expand_period` (step 4) failed, ending the order.  
- `period_expanded` was never achieved, despite being a required output.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Store Expansion as a Prerequisite for Indexing

**Supported Rule**:  
Expanding the store group (`expand_store`) is a valid initial step when the worksheet contains a supplier batch, as it generates `store_expanded` and does not immediately void the candidate. This action is compatible with the starting_stock of `base_worksheet` and `account_index`.

**Applicability**:  
- **Observed Success**: In trajectory R14, `expand_store` completed successfully (step 2), confirming it is a permissible operation when the store group is exposed.  
- **Resource Cost**: Consumed 1 work unit and 1 call, aligning with the instruction to minimize calls.  

**Unresolved Cases**:  
- **Indexing Accounts**: The attempt to run `index_accounts` (step 4) voided the candidate, likely due to missing prerequisites. The evidence does **not confirm** whether `account_expanded` or `dictionary_attached` were required but **rules out** executing `index_accounts` without ensuring these dependencies.  
- **Alternative Pathways**: Untested possibilities include expanding the account group (`expand_account`) or attaching the dictionary (`load_dictionary`) before indexing. These steps were not attempted in R14 and cannot be ruled out based on the current data.  

**Key Constraint**:  
A single example (R14) cannot establish an "always" rule. While `expand_store` is safe, the failure of `index_accounts` highlights that indexing operations may depend on untested prerequisites (e.g., account expansion or dictionary attachment). Future tasks must verify these dependencies explicitly.  

**Cited Observations**:  
- Trajectory R14: `expand_store` succeeded (step 2), but `index_accounts` failed (step 4), ending the order.  
- Terminal feedback: "Applying an operation with a missing prerequisite... voids the only candidate."
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Ensure `source_rows` are available before invoking `map_lines`**

#### Observations:
- In trajectory **R15**, the attempt to apply `map_lines` failed with a **candidate_void** error. This occurred because the prerequisite `source_rows` were **not present** in the worksheet at the time of execution. 
- The `available_outputs` after initial steps included `account_expanded`, `store_expanded`, and `account_index`, but **not** `source_rows`. 
- The evidence **rules out** using `map_lines` without `source_rows` being explicitly available or generated by prior steps.

#### Untested Possibility:
- The trajectory **does not test** whether expanding groups (e.g., `expand_store`, `expand_account`) would generate `source_rows` as a side effect. This remains an unresolved alternative explanation for fulfilling the prerequisite of `map_lines`.

#### Applicability:
- Always verify that `source_rows` exist in `available_outputs` before invoking `map_lines`. If absent, consider expanding groups or checking if prior steps (e.g., supplier batch processing) implicitly generate them. 
- This rule applies to any task requiring `mapped_rows` as an intermediate step.

#### Unresolved Cases:
- Whether `expand_*` operations (e.g., `expand_store`, `expand_account`) could generate `source_rows` is untested in this trajectory. Alternative workflows may require such expansions to unlock prerequisites.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Attach the account dictionary before mapping lines**  
**Observations**:  
- In trajectory R16, calling `map_lines` without prior `load_dictionary` caused irreversible failure (`candidate_void`).  
- The `load_dictionary` tool produces `dictionary_attached`, which is not explicitly listed as a prerequisite for `map_lines` in the tool descriptions.  
- The available outputs after `index_accounts` included `source_rows` (a prerequisite for `map_lines`), but the failure suggests an untested dependency on `dictionary_attached`.  

**Supported Rules**:  
- **Necessity of `load_dictionary`**: The evidence rules out proceeding to `map_lines` without attaching the dictionary.  
- **Ordering**: `load_dictionary` must precede `map_lines` to avoid voiding the candidate.  

**Unresolved Cases**:  
- Whether `dictionary_attached` is a general prerequisite for `map_lines` or specific to this instance.  
- Whether other operations (e.g., `aggregate`) might also depend on the dictionary.  

**Alternative Explanations**:  
- The failure could stem from missing `period_expanded` or `store_expanded`, but these were present in available outputs.  
- The tool descriptions do not explicitly link `map_lines` to `dictionary_attached`, so this dependency is inferred from the failure.  

**Applicability**:  
- Apply `load_dictionary` before `map_lines` in workflows requiring reporting line assignments.  
- Verify all prerequisites (including inferred ones) before invoking tools.  

**Cited Trajectory**:  
- R16: `map_lines` failed after `index_accounts` but before `load_dictionary`, leading to `candidate_void`.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Map Lines Before Aggregation**

#### Supported Rules:
- **Prerequisite Dependency**: The `aggregate` tool must be preceded by `map_lines` to produce `mapped_rows`, which is a required input for aggregation.  
  - *Evidence*: Trajectory **R17** failed when `aggregate` was called before `map_lines`, voiding the candidate. The required output `mapped_rows` was not present in `available_outputs` at the time of aggregation.  
  - *Applicability*: Always true for this task configuration. Aggregation cannot proceed without first mapping source rows to reporting lines.  

#### Untested Possibilities:
- **Alternative Grouping Keys**: The failure might have been due to invalid grouping keys (not the absence of `mapped_rows`).  
  - *Not Ruled Out*: The trajectory does not confirm whether grouping keys were correctly specified for `aggregate`.  

#### Resolved Cases:
- **Invalid Early Aggregation**: Attempting `aggregate` before `map_lines` is invalid and voids the candidate.  
  - *Confirmed by*: The irreversible failure in **R17** when `aggregate` was called after `load_dictionary` but before `map_lines`.  

#### Unresolved Cases:
- **Dictionary Attachment Timing**: Whether `load_dictionary` must precede `map_lines` (not tested in this trajectory).  
- **Resource Constraints**: Whether work unit limits could prevent completing `map_lines` first (not applicable here, as 7 work units were available).  

#### Skill Summary:
> **Always perform `map_lines` before `aggregate` to ensure `mapped_rows` is available.** This avoids voiding the candidate due to missing prerequisites. Do not assume grouping keys are valid without testing.  

**Cited Trajectory**: R17 (failed due to premature aggregation).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Expand Period Group for Period Key Materialization

**Supported Rule**:  
To materialize the period key on records (required output `period_expanded`), the `expand_period` tool must be applied. This is inferred from the failed publication in trajectory **R18**, where `expand_store` and `expand_account` were completed but `period_expanded` was missing. The system rejected publication despite partial expansion, confirming that `period_expanded` is a strict prerequisite.

**Applicability**:  
This rule applies when the deliverable explicitly requires `period_expanded` and the worksheet lacks it. The trajectory shows that completing other expansions (store, account) without `period_expanded` is insufficient.

**Unresolved Cases**:  
- Whether `expand_period` alone suffices for publication (not tested in R18).  
- If additional dependencies (e.g., `map_lines` or `aggregate`) interact with `period_expanded` (no evidence in this case).  

**Observations from R18**:  
- `expand_store` and `expand_account` completed but did not trigger publication.  
- Publication failed due to missing `period_expanded`, despite meeting other resource constraints.  
- `expand_period` was never attempted, leaving its necessity unconfirmed but strongly implied.  

**Alternative Explanations**:  
- The supplier’s batch might already contain `period_expanded` (unlikely, as it was listed as missing in `initially_missing_outputs`).  
- A different tool order (e.g., `expand_period` first) might resolve the issue.  

**Actionable Insight**:  
Prioritize `expand_period` when the deliverable requires `period_expanded`, as its absence directly blocks publication.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment Requirement

**Observations Established:**
- The required output `dictionary_attached` is necessary for successful publication in this work order.
- The trajectory shows that expanding groups (`expand_period`) and inspecting did not produce `dictionary_attached`, leading to publication rejection.
- The `load_dictionary` tool, which produces `dictionary_attached`, was not used in this attempt.

**Untested Possibility:**
- Whether `load_dictionary` could have been applied directly to fulfill the target without prior expansions (e.g., `expand_account` or `expand_store`).

**Evidence-Ruled-Out Cases:**
- Expanding groups (`expand_period`, `expand_account`, `expand_store`) alone is insufficient to meet the deliverable requiring `dictionary_attached`.
- Publication without `dictionary_attached` is invalid, as confirmed by the rejected submission in trajectory **R19**.

**Notes:**
- A single trajectory cannot confirm if `load_dictionary` is universally required for all "dictionary handoff" tasks, but it is necessary here.
- Alternative explanations (e.g., dictionary already attached via supplier batch) are unresolved but unlikely given the initial missing outputs.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**When the target requires delivering original postings with period, store, and account details, expand account and period groups, map lines to assign reporting lines, and aggregate store totals. However, publication may fail if required outputs (e.g., `source_rows`) are incomplete or if prerequisites like dictionary attachment are missing.**  

#### Observations from Trajectory R20:  
- **Established Conditions**:  
  - Expanding `account` and `period` groups, mapping lines, and aggregating store totals are part of the workflow.  
  - `source_rows` appeared in available outputs after `expand_period` (step 3), but publication still failed.  
  - The `load_dictionary` step was executed early, but no evidence confirms it resolved data mapping issues.  

- **Untested Possibility**:  
  - The `source_rows` output might lack required fields (e.g., signed amounts) despite being present.  

- **Evidence-Ruled-Out Cases**:  
  - Reusing `store_expanded` from starting_stock without re-expanding it (as done in step 3) would not suffice, as the trajectory explicitly expanded it.  
  - Aggregation alone (step 5) does not guarantee publication success without confirming all deliverable requirements.  

#### Notes:  
- The failure to publish despite completing `source_rows`, `mapped_rows`, and `store_totals` suggests unresolved dependencies (e.g., incomplete data validation or missing dictionary mappings).  
- Alternative explanations include insufficient work units or unmet deliverable formatting rules.
</trajectory_skill>