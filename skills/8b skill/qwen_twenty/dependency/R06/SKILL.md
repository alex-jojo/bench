<trajectory_skill id="R01">


### Provisional Skill:  
**Direct Expansion for Required Output**  
When the target deliverable explicitly requires an output like `account_expanded`, applying the corresponding expansion tool (`expand_account`) directly satisfies the requirement without necessitating intermediate steps (e.g., indexing, mapping, or aggregation). This approach minimizes calls and aligns with the observed success in trajectory R01.  

### Observations & Applicability:  
- **Established**: In R01, `expand_account` produced `account_expanded`, which matched the required output, enabling immediate publication.  
- **Untested Possibilities**: Other tools (e.g., `load_dictionary`, `index_accounts`) might interact with `expand_account` in different workflows, but this trajectory does not explore such dependencies.  
- **Rules Out**: No evidence supports needing additional steps (e.g., mapping or aggregation) to achieve `account_expanded` in this context.  

### Reservations:  
This rule applies only to cases where the required output is a direct product of an expansion tool. For deliverables requiring derived outputs (e.g., `store_totals`), alternative steps (e.g., `aggregate`) would be necessary. A single example cannot confirm universal applicability.  

**Citation**: Trajectory R01 demonstrates that `expand_account` sufficed for `account_expanded`, but other scenarios may demand additional processing.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Period Expansion for Target Output

**Supported Rule:**  
If the required output is `period_expanded` and it is not already present in `available_outputs`, apply `expand_period` to materialize the period key. This directly produces the necessary output for the target deliverable.  

**Applicability:**  
This rule applies when the work order explicitly requires `period_expanded` (e.g., "Hand off the worksheet with the period key materialized") and the initial `starting_stock` does not include it. The trajectory confirms that `expand_period` generates `period_expanded` as a standalone output, bypassing dependencies on other tools like `map_lines` or `aggregate`.  

**Unresolved Cases:**  
- **Alternative Path:** If the target required aggregation (`store_totals`) or mapping (`mapped_rows`), this trajectory’s steps (e.g., `expand_account`, `expand_period`) would not suffice. However, the evidence here rules out such scenarios for this instance.  
- **Tool Reusability:** The `expand_period` tool is single-use; reapplying it after `period_expanded` is available would void the candidate (as per the "processing is single-use" constraint).  

**Citation:**  
Trajectory `R02` demonstrates that `expand_period` directly produces `period_expanded` (step 3), enabling successful publication (step 4). The `period_expanded` output is explicitly listed as a required deliverable, and the tool’s output matches this requirement.  

**Note:** This example does not establish a universal "always" rule. Other workflows may require additional steps (e.g., `load_dictionary` or `index_accounts`) depending on the target’s complexity.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Store Expansion for Target Output  
**Rule**: When the required output is `store_expanded`, expanding the store group directly (via `expand_store`) and publishing immediately achieves the deliverable in minimal steps.  
**Applicability**: Valid for work orders where `store_expanded` is the sole required output and no additional grouping (e.g., account or period) is needed.  
**Observations**:  
- Trajectory R03 demonstrates that `expand_store` produces `store_expanded` without prerequisites, enabling direct publication.  
- The sequence `expand_store → publish` uses 2 calls (optimal), avoiding unnecessary steps like `map_lines` or `aggregate`.  
**Unresolved Cases**:  
- If multiple groupings (e.g., store + account) are required, this skill does not apply.  
- The absence of prerequisites (e.g., `dictionary_attached`) is untested here but not critical for this specific deliverable.  
**Caveat**: This rule is derived from a single trajectory and does not generalize to all scenarios. Other workflows may require additional steps or tool orders.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Account Index Delivery via Direct Mapping  
**Supported Rule**: If the required output is `account_index` and the starting_stock includes `base_worksheet` and `dictionary_attached`, then applying `index_accounts` followed by `publish` completes the task in two steps.  
**Applicability**: Valid for work orders requiring a direct linkage between source accounts and supplier records without intermediate expansions (e.g., `expand_account`, `map_lines`).  
**Unresolved Cases**:  
- **Untested Possibility**: Could additional tools like `inspect` or `aggregate` be required in alternative workflows?  
- **Evidence Rules Out**: The trajectory confirms that `index_accounts` alone produces the required `account_index`, making further expansions unnecessary.  
**Observations**:  
- Trajectory **R04** shows `index_accounts` generates `account_index` (step 2), enabling immediate publication (step 4) without needing `map_lines` or group expansions.  
- Publication was accepted (`task_success`: true), validating the sequence.  
**Limitation**: This rule applies only to cases where `account_index` is the sole required output and prerequisites (`dictionary_attached`) are pre-satisfied.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Mapping Requires Indexing and Expansion

**Supported Rules:**  
To produce `mapped_rows`, the sequence `index_accounts` → `expand_store` → `map_lines` → `publish` is necessary. This was validated in trajectory **R05**, where these steps led to a successful publication. The `index_accounts` tool creates `account_index`, which is a prerequisite for `map_lines`, while `expand_store` generates `store_expanded`, ensuring the worksheet contains all required expanded groups for mapping.  

**Applicability:**  
This sequence applies when the target output is `mapped_rows` and the starting_stock includes `account_expanded` but not `account_index`. The `index_accounts` step is critical to link source accounts to supplier keys, even if `account_expanded` is present.  

**Unresolved Cases:**  
- **Alternative Path:** If `account_index` is already available (e.g., from prior steps), `index_accounts` might be redundant. However, the evidence in R05 rules out skipping `index_accounts` when `account_expanded` is present, as the trajectory explicitly required it.  
- **Missing Prerequisites:** If `store_expanded` is absent, `map_lines` cannot proceed, but this was not tested in the trajectory.  

**Observations:**  
- **R05** confirms that `index_accounts` and `expand_store` are prerequisites for `map_lines`.  
- The publication was accepted after `map_lines`, validating the sequence.  
- No evidence exists for alternative paths (e.g., skipping `expand_store`), as the trajectory adheres strictly to the sequence.  

**Caveats:**  
This skill is provisional and applies to cases matching R05's conditions. Other configurations (e.g., pre-existing `account_index`) may require adjustments.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill:  
**Sequence of Operations for Generating Mapped Rows**  
- **Required Steps**: Load the dictionary (`load_dictionary`), build the account index (`index_accounts`), map lines to reporting rows (`map_lines`), and publish the result (`publish`).  
- **Dependency Chain**:  
  - `load_dictionary` produces `dictionary_attached`, which is a prerequisite for `index_accounts`.  
  - `index_accounts` generates `account_index`, required for `map_lines` to assign reporting lines to source accounts.  
  - `map_lines` creates `mapped_rows`, the target output, which must be published to complete the work order.  
- **Applicability**: Valid when the starting_stock includes `source_rows`, `account_expanded`, `period_expanded`, `store_expanded`, and the base worksheet.  

### Observations:  
- **Confirmed**: The trajectory successfully generates `mapped_rows` via the sequence above, with no irreversible failures.  
- **Rules Out**: Deviating from this order (e.g., skipping `load_dictionary` or `index_accounts`) would leave prerequisites unmet, causing the workflow to fail.  
- **Unresolved**: The role of `expand_account`, `expand_period`, and `expand_store` is unspecified here, as they are not used in this trajectory. Alternative explanations may involve their use in other contexts.  

### Citation:  
Trajectory **R06** (synthetic) demonstrates the efficacy of this sequence, achieving the target output in 4 calls with optimal efficiency.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Store Totals Generation via Sequential Processing

**Supported Rules:**  
1. **Necessary Sequence:** To produce `store_totals`, the worksheet must first execute `index_accounts` (to create `account_index`), followed by `map_lines` (to generate `mapped_rows`), and finally `aggregate` (to derive `store_totals`). This sequence is required to satisfy dependencies:  
   - `aggregate` depends on `mapped_rows` (from `map_lines`) and `account_index` (from `index_accounts`).  
   - `map_lines` requires `source_rows` (supplied in `starting_stock`) and `dictionary_attached` (supplied in `starting_stock`).  
   - `index_accounts` is mandatory to link accounts to supplier records.  

2. **Publication Trigger:** Once `store_totals` is generated, `publish` must be called immediately to submit the deliverable. The trajectory confirms that publication is valid only when all required outputs (`store_totals`, `account_expanded`, `period_expanded`, `store_expanded`) are present.  

**Applicability:**  
This sequence applies to work orders requiring `store_totals` as the deliverable, provided the starting stock includes `source_rows`, `dictionary_attached`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  

**Unresolved Cases:**  
- **Alternative Orders:** The trajectory does not test whether omitting `index_accounts` or `map_lines` could produce `store_totals` via other means (e.g., direct aggregation of `source_rows`). Such possibilities remain untested.  
- **Prerequisite Conflicts:** If `aggregate` is attempted before `map_lines`, the tool would fail (as `mapped_rows` is a prerequisite). This is ruled out by the trajectory’s success, but the evidence does not confirm whether other missing prerequisites (e.g., unexpanded groups) would also cause failure.  

**Citation:**  
Trajectory `R07` demonstrates the optimal 4-call sequence (`index_accounts`, `map_lines`, `aggregate`, `publish`) achieving `task_success` with `success_and_optimal` status. This validates the necessity of the sequence but does not generalize to all scenarios.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: **Expanding Account, Period, and Store Groups Enables Source Rows Publication**

#### **Supported Rules**  
1. **Necessity of Group Expansions**:  
   To deliver `source_rows` (the required output), the trajectory demonstrates that expanding the **account**, **period**, and **store** groups is mandatory. These expansions (producing `account_expanded`, `period_expanded`, and `store_expanded`) unlock the availability of `source_rows` on the worksheet. This aligns with the observation that `source_rows` appears in `available_outputs` only after these three expansions.  

2. **Optimal Call Efficiency**:  
   The trajectory uses **4 calls** (expanding three groups + publishing), matching the minimum required (`minimum_total_calls`: 4). This confirms that no redundant steps (e.g., unnecessary mappings or aggregations) were performed, and the sequence is optimal for this instance.  

3. **Precondition Dependency**:  
   The starting_stock includes `account_index` and `dictionary_attached`, which are prerequisites for mapping or indexing. However, these were not explicitly used in the steps, suggesting that the `source_rows` availability may depend on the expanded groups rather than direct mapping. This highlights a potential ambiguity: **whether `source_rows` is derived from expanded groups or requires additional processing** (e.g., `map_lines`).  

#### **Unresolved Cases**  
- **Alternative Explanation**: The `source_rows` might require `map_lines` to assign reporting lines, but the trajectory bypassed this step. This could indicate either:  
  - The `source_rows` were already pre-populated via the base worksheet, or  
  - The `map_lines` tool is unnecessary in this configuration.  
  **Evidence does not rule out either possibility**, as the trajectory succeeded without invoking `map_lines`.  

- **Generalizability**: This rule applies to instances where `source_rows` is the target and `account_index`/`dictionary_attached` are present. However, **other workflows might require additional steps** (e.g., `aggregate` or `map_lines`) depending on data structure.  

#### **Citations**  
- **Trajectory R08**: Expands all three groups (`expand_account`, `expand_period`, `expand_store`) before publishing, achieving a valid submission with `source_rows` available.  
- **Observation**: The `source_rows` appears in `available_outputs` only after the three expansions, confirming their necessity.  

#### **Applicability**  
This skill is valid for work orders requiring `source_rows` as output, provided the starting_stock includes `account_index` and `dictionary_attached`. It does **not** apply to cases where `source_rows` depends on `map_lines` or other tools not tested here.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment Dependency  
**Rule:** To achieve the required output `dictionary_attached`, the `load_dictionary` tool must be applied after ensuring the worksheet contains `source_rows` (via `expand_store` or similar expansion). This sequence is critical in this instance, as evidenced by trajectory R09.  
**Applicability:** Validates when the target deliverable explicitly requires `dictionary_attached` and `source_rows` are missing initially.  
**Unresolved Cases:**  
- **Alternative Path:** Could `load_dictionary` succeed without `expand_store` in other configurations? The evidence rules this out here, but the synthetic nature of the trajectory prohibits generalization.  
- **Prerequisite Overlap:** If `source_rows` are already present, `expand_store` may be optional, but this case necessitates it.  
**Observation:** Trajectory R09’s success hinges on `load_dictionary` being called after `expand_store`, which introduces `source_rows` to the worksheet. This aligns with the tool’s dependency on unprocessed data. The terminal acceptance of the publication confirms the necessity of this sequence for the deliverable.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Mapped Rows Require Indexed Accounts and Expanded Groups**

**Supported Rules:**  
To produce `mapped_rows` (the required output for reporting-line detail), the following steps must be performed in this order:  
1. **Expand the period group** (`expand_period`) to unlock period-level data.  
2. **Index accounts** (`index_accounts`) to link source accounts to supplier records.  
3. **Expand the store group** (`expand_store`) to unlock store-level data.  
4. **Map lines** (`map_lines`) to assign reporting lines to original postings.  

**Applicability:**  
This sequence is valid when the initial worksheet includes `account_expanded` and `dictionary_attached` (as in the example), and the target deliverable requires `mapped_rows`. The steps ensure prerequisites for `map_lines` (e.g., `account_index`, expanded groups) are met.  

**Unresolved Cases:**  
- **Alternative orderings**: The trajectory does not test whether expanding the store or period first affects success.  
- **Missing prerequisites**: If `account_expanded` or `dictionary_attached` is absent, this sequence would fail, but the example assumes they are available.  
- **Redundant steps**: Expanding the account group (`expand_account`) is not used here, but it may be required in other scenarios.  

**Observations from Trajectory R10:**  
- The sequence successfully produced `mapped_rows` and achieved publication.  
- The `account_index` (generated by `index_accounts`) and expanded groups (`period_expanded`, `store_expanded`) were critical prerequisites for `map_lines`.  
- The workflow avoids unnecessary steps (e.g., `expand_account` was already present in starting_stock).  

**Caveats:**  
This example does not confirm this sequence is the only valid path. Other tool orders might work under different conditions (e.g., if `expand_account` is required). Always verify prerequisites before applying operations.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Period Expansion Precedence and Prerequisites  

**Supported Rule**:  
If the `expand_period` tool is applied after other operations (e.g., `index_accounts`), it may result in a `candidate_void` failure due to irreversible processing conflicts. This rules out using `expand_period` in this sequence for the given conditions.  

**Applicability**:  
This rule applies specifically to trajectories where `expand_period` is attempted after modifying the worksheet with tools like `index_accounts` or `load_dictionary`, and where the base worksheet’s state is altered. It does not generalize to all cases.  

**Unresolved Cases**:  
- **Alternative Order**: The failure might be mitigated by applying `expand_period` earlier in the workflow (before `index_accounts`), but this remains untested in this instance.  
- **Prerequisite Checks**: The failure could stem from missing prerequisites (e.g., unprocessed `source_rows` or unexpanded groups), which are not explicitly documented in the trajectory.  

**Observations**:  
- Trajectory **R11** failed at `expand_period` (step 4), with a `candidate_void` error, confirming that the step cannot be applied in this sequence.  
- The required output `period_expanded` was never achieved, and the task was scrapped.  

**Caveat**:  
A single failure does not establish an "always" rule. Other trajectories might succeed with different tool orders or prerequisites.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Prerequisite Dependency for `index_accounts`  
**Supported Rule**: The `index_accounts` tool requires the `dictionary_attached` output to be present before it can execute successfully.  
**Applicability**: This rule applies when the `index_accounts` step fails with a candidate void, and the `dictionary_attached` output is absent from the worksheet.  
**Observations**:  
- In trajectory **R12**, the `index_accounts` step failed (candidate voided) despite prior steps expanding `period_expanded`, `store_expanded`, and exposing `source_rows`.  
- The `dictionary_attached` output was never generated, as it was listed as initially missing and no `load_dictionary` tool was invoked.  
- The failure rules out the possibility that `index_accounts` could succeed without the dictionary, implying a dependency on `dictionary_attached`.  

**Unresolved Cases**:  
- The failure could also stem from missing prerequisites like `mapped_rows` or incomplete data in `source_rows`, which were not tested in this trajectory.  
- The order of operations (e.g., `expand_store` before `load_dictionary`) may influence success, but this requires further validation.  

**Caveat**: This rule is provisional and applies only to the specific failure pattern observed in **R12**. It does not establish a universal dependency for all instances.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: **Avoid `expand_store` in this context**

**Observations:**  
In trajectory R13, attempting to expand the store group (`expand_store`) resulted in an irreversible failure (`candidate_void`), ruling out its use for achieving the required output `store_expanded`. The task failed to meet the deliverable despite prior successful steps like `expand_account`.  

**Rules Established:**  
- **`expand_store` is invalid here**: The operation directly voids the candidate, indicating a prerequisite is missing or the store group is already expanded.  
- **No alternative steps explored**: The trajectory did not attempt tools like `index_accounts` or `map_lines` to indirectly achieve `store_expanded`, leaving unresolved possibilities.  

**Untested Possibilities:**  
- The store group might require prior indexing (`index_accounts`) or dictionary loading (`load_dictionary`) to expand.  
- Other tools (e.g., `aggregate`, `map_lines`) might indirectly contribute to the deliverable, but their relevance is unconfirmed.  

**Unruled Cases:**  
- If `expand_store` fails due to missing prerequisites, completing `index_accounts` or `load_dictionary` might enable it.  
- The failure could stem from an untested dependency chain, such as requiring `period_expanded` before `store_expanded`.  

**Applicability:**  
This skill applies to workflows requiring `store_expanded` where `expand_store` fails, but not to cases where the store group is already expanded or prerequisites are met.  

**Citation:** Trajectory R13 (step 4) confirms `expand_store` leads to a void, invalidating its use in this instance.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Order of Operations for Dictionary and Account Expansion  
**Supported Rule**: Loading the dictionary (`load_dictionary`) must precede expanding the account group (`expand_account`) to avoid irreversible failure.  
**Applicability**: This rule applies when the workflow requires both `load_dictionary` and `expand_account` in the same order, and the dictionary attachment is a prerequisite for account expansion.  
**Unresolved Cases**: The failure in trajectory R14 could stem from other dependencies (e.g., missing prerequisites for `expand_account` or conflicting state changes). The sequence here is a provisional fix, but alternative explanations (e.g., resource constraints, tool-specific constraints) remain possible.  
**Cited Evidence**: Trajectory R14 (step 4) shows that attempting `load_dictionary` after `expand_account` caused a candidate void, ruling out this order. The example does not establish a universal "always" rule, as other contexts might require different sequences.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: `map_lines_requires_source_rows`

**Supported Rule**:  
`map_lines` must be preceded by the availability of `source_rows` in the worksheet. Attempting to execute `map_lines` without `source_rows` results in an irreversible failure (candidate void), as demonstrated in trajectory **R15**.

**Applicability**:  
This rule applies when the target deliverable requires `mapped_rows` as an intermediate step (e.g., for aggregation to `store_totals`). It is critical to verify `source_rows` availability before invoking `map_lines`.

**Unresolved Case**:  
The trajectory does not explicitly show how `source_rows` are generated. If `source_rows` are not part of the starting stock or produced by any listed tool, this could indicate a missing prerequisite in the workflow. However, the evidence from R15 confirms that `map_lines` cannot proceed without `source_rows`.

**Alternative Explanations**:  
1. **Missing Tool**: If `source_rows` are not generated by any tool in the provided interface, the workflow may be incomplete.  
2. **Order Dependency**: `source_rows` might depend on an unlisted operation (e.g., data extraction from the base worksheet).  
3. **Prerequisite Check**: The `inspect` tool could be used to verify `source_rows` presence before invoking `map_lines`, though this is not explicitly tested in the trajectory.

**Citation**:  
Trajectory **R15** (step 4) shows that `map_lines` failed with an irreversible candidate void, confirming the necessity of `source_rows` for its execution.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Indexing Accounts Before Mapping Lines**

**Supported Rules:**  
1. **Prerequisite Dependency:** The `map_lines` tool requires the `account_index` output produced by the `index_accounts` tool. Attempting `map_lines` without `account_index` results in a voided candidate (as observed in trajectory R16).  
2. **Order of Operations:** To avoid failure, `index_accounts` must be executed before `map_lines`. This aligns with the tool's purpose of linking source accounts to supplier records, which is critical for mapping.  

**Applicability:**  
- This rule applies when the target deliverable involves mapping original postings to reporting lines (e.g., `mapped_rows` → `store_totals`).  
- It is necessary when the worksheet lacks an `account_index` or when `map_lines` fails due to missing prerequisites.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `map_lines` succeed without `index_accounts` in alternative configurations (e.g., pre-existing `account_index`)? The evidence in R16 rules out this scenario, as the failure was explicitly tied to missing `account_index`.  
- **Alternative Explanation:** If `map_lines` fails for other reasons (e.g., invalid data), the tool might void the candidate independently of `index_accounts`. However, the trajectory’s failure is explicitly attributed to the absence of `account_index`.  

**Observations Cited:**  
- Trajectory R16: Step 4’s `map_lines` failure coincided with the absence of `account_index` (initially missing outputs included `account_index`).  
- Terminal feedback: The task was scrapped due to the voided candidate, confirming the necessity of `index_accounts` for successful mapping.  

**Note:** This skill does not establish an "always" rule but highlights a critical dependency in this instance. Further testing would validate broader applicability.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Order of Operations for Mapping and Aggregation**

**Supported Rules:**  
1. **Map Before Aggregate**: The `map_lines` tool must be executed before `aggregate` to ensure `mapped_rows` is available as a prerequisite. Using `aggregate` without first completing `map_lines` voids the candidate, as observed in trajectory R17.  
2. **Inspect Prerequisites**: Use `inspect` to verify available outputs (e.g., `mapped_rows`) before applying tools like `aggregate`. Missing prerequisites (e.g., `mapped_rows` not yet generated) lead to irreversible failures.  

**Applicability:**  
- Valid when the target deliverable requires `mapped_rows` (e.g., reporting-line detail).  
- Applicable to workflows where `aggregate` depends on `mapped_rows` for grouping keys.  

**Unresolved Cases:**  
- **Untested Possibility**: If `aggregate` is applied after `map_lines` but before `inspect`, would the outcome differ?  
- **Ruled Out**: Applying `aggregate` without `mapped_rows` (as in R17) permanently voids the candidate.  

**Caveat:**  
A single trajectory (R17) cannot confirm universal rules. This skill applies to scenarios with similar prerequisites and deliverables.  

**Citation:**  
Trajectory R17 demonstrates that `aggregate` fails when `mapped_rows` is missing, confirming the necessity of `map_lines` first.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Store Expansion Requirement  
**Supported Rule**: The deliverable "store_expanded" is a mandatory output for successful publication. Expanding only account and period groups (as done in trajectory R18) is insufficient.  
**Applicability**: This rule applies when the target requires "store_expanded" and the starting_stock includes prerequisites like "base_worksheet", "account_index", and "dictionary_attached".  
**Unresolved Case**: The trajectory did not attempt "expand_store", leaving uncertainty about whether store expansion could have been deferred or combined with other steps.  
**Evidence**:  
- Trajectory R18 failed publication due to missing "store_expanded" (terminal task_success: false).  
- Available outputs after step 3 included "period_expanded" but not "store_expanded", confirming its absence.  
**Alternative Explanation**: The order of operations (e.g., expanding store before account/period) might affect outcomes, but the evidence does not test this.  
**Ruled Out**: Expanding account and period alone cannot satisfy the target deliverable.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Account Index Generation via `index_accounts` is Required Before Publication**

#### **Supported Rules**  
1. **Mandatory Processing Step**: The `index_accounts` tool must be applied to produce the `account_index` output, which is the target deliverable.  
   - **Applicability**: This rule applies when the work order explicitly requires the `account_index` output (e.g., "Deliver the batch index linking each source account code to its supplier record key").  
   - **Evidence**: In trajectory R19, the `account_index` was never generated, and publication failed immediately after an incomplete step (step 4). The `index_accounts` tool was absent from the executed steps.  

2. **Order of Operations**: Expansions (e.g., `expand_store`) and inspections are insufficient to satisfy the deliverable.  
   - **Applicability**: This rule applies when the deliverable depends on a specific tool's output (e.g., `account_index`) rather than intermediate expansions or inspections.  
   - **Evidence**: Trajectory R19 expanded `store_expanded` but failed to generate `account_index`, leading to a rejected publication.  

3. **Single-Use Processing**: Applying an operation already performed by the supplier or during the order voids the candidate.  
   - **Applicability**: This rule applies when redundant steps (e.g., re-expanding a group) are attempted.  
   - **Evidence**: The trajectory included `expand_store` but no subsequent steps to resolve the missing `account_index`, indicating a failed attempt to bypass the required processing.  

#### **Unresolved Cases**  
- **Alternative Explanations**:  
  - The `load_dictionary` tool might be required to attach the account dictionary, but trajectory R19 did not use it. This could be a dependency for `index_accounts`, but the evidence does not confirm this.  
  - The `map_lines` tool might be necessary for mapping source rows, but the trajectory’s target deliverable does not explicitly require this.  

#### **Citations**  
- **Trajectory R19**: The absence of `index_accounts` and the failed publication confirm that `account_index` is a prerequisite.  
- **Observation**: The `account_index` was never produced, and publication was rejected without it.  

#### **Limitations**  
- This skill applies only to work orders requiring the `account_index` output. It does not generalize to deliverables involving `mapped_rows`, `store_totals`, or other outputs.  
- The trajectory does not test whether `load_dictionary` or `map_lines` are required, so their necessity remains unresolved.  

This skill emphasizes the criticality of generating the exact deliverable output (`account_index`) via its designated tool (`index_accounts`) before attempting publication.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Sequence of Expansions and Mapping for Source Postings**

**Supported Rules:**  
1. **Expand Store First:** To generate `source_rows`, the `expand_store` tool must be applied before `map_lines`. This is evidenced by the trajectory where `source_rows` appears in `available_outputs` after `expand_store` (Step 3).  
2. **Mapping Requires Indexing:** The `map_lines` tool depends on `account_index` (produced by `index_accounts` in Step 1) and `dictionary_attached` (preloaded in `starting_stock`). The trajectory confirms `mapped_rows` is available after `map_lines` (Step 4).  
3. **Aggregation Precedes Publication:** `aggregate` (Step 5) produces `store_totals`, which may be a prerequisite for publication. However, the terminal outcome shows publication was rejected despite these steps, suggesting additional requirements (e.g., `period_expanded` or `store_expanded`).  

**Applicability:**  
- Valid for workflows requiring `source_rows` and `store_totals` as deliverables.  
- Assumes `dictionary_attached` and `account_expanded` are preloaded.  

**Unresolved Cases:**  
- **Publication Rejection:** The trajectory’s terminal feedback indicates publication failed (`task_success`: false), but the exact cause is unclear. Possible untested possibilities include:  
  - Missing `period_expanded` (available in Step 2) or `store_expanded` (available in Step 3) as prerequisites.  
  - Incorrect ordering of `aggregate` relative to `map_lines`.  
- **Single Example Limitation:** This trajectory cannot confirm whether `aggregate` is always required before publication or if it’s context-dependent.  

**Citations:**  
- Trajectory ID: `R20` (Step 3: `source_rows` appears after `expand_store`).  
- Terminal observation: `publication_rejected` with `store_totals` and `mapped_rows` present.  

**Preserved Alternatives:**  
- The rejection might stem from unmet legal operation dependencies (e.g., unexpanded groups).  
- The `publish` tool may require explicit validation of `source_rows` formatting, not just its existence.
</trajectory_skill>