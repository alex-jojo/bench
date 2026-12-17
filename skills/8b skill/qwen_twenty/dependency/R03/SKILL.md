<trajectory_skill id="R01">


### Provisional Skill: Store Expansion for Direct Output Delivery  
**Supported Rule**: If the required output is `store_expanded` and the worksheet contains a base worksheet without pre-expanded groups, expanding the store group (`expand_store`) directly produces the necessary output, enabling publication.  
**Applicability**: Valid when the work order’s target explicitly requires `store_expanded` and no other grouping (e.g., account, period) is needed.  
**Unresolved Cases**:  
- **Alternative Paths**: Other tools like `map_lines` or `aggregate` might also achieve the goal in different contexts, but this trajectory does not test their necessity.  
- **Preconditions**: Assumes the base worksheet is unexpanded and no prior operations (e.g., `load_dictionary`) are required.  

**Observations**:  
- **Trajectory R01** confirms that `expand_store` alone suffices to generate `store_expanded`, which meets the deliverable requirement.  
- **Publication Success**: The episode ends with a valid submission (`publication_accepted`) after 2 calls, ruling out the need for additional steps in this specific case.  
- **Excluded Possibilities**: Tools like `index_accounts` or `map_lines` are not required here, but their necessity in other scenarios remains untested.  

**Limitation**: This rule is context-specific to the `store_expanded` output and cannot generalize to all work orders.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Group Expansion Sequence for Account Materialization**

**Supported Rule:**  
To achieve the required output `account_expanded` for the "Account handoff" task, expand the `store` group **before** expanding the `account` group. This sequence ensures the worksheet meets the deliverable criteria for publication.

**Applicability:**  
This rule applies when the task requires `account_expanded` as the final output, and the initial worksheet contains `base_worksheet` and `dictionary_attached` but lacks `store_expanded` and `account_expanded`. It assumes the need to open outermost groups sequentially, as per tool descriptions.

**Unresolved Cases:**  
- **Alternative Order:** Expanding `account` first might also work if `store_expanded` is not a prerequisite for `account_expanded`. This remains untested.  
- **Dependency Ambiguity:** The tool descriptions do not explicitly state dependencies between `expand_store` and `expand_account`, leaving room for alternative valid sequences.  

**Observations from Trajectory R02:**  
- Expanding `store` (step 2) and `account` (step 3) produced `store_expanded` and `account_expanded`, respectively.  
- Publishing after these steps was accepted (step 4), confirming the sequence as valid.  
- The evidence rules out the possibility of achieving `account_expanded` without first expanding `store` in this context, though this may not generalize.  

**Caveats:**  
- A single trajectory cannot confirm this is the only valid sequence.  
- If `store_expanded` were already present, expanding `account` directly might suffice.  

**Citation:**  
Trajectory ID: `R02` (synthetic, actual_configurable_CPU_backend_reference_execution).
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill:  
**When the required output is `period_expanded`, applying `expand_period` directly produces the necessary result without requiring intermediate steps.**  

---

### Observations Established:  
1. **Success via Direct Expansion**: The trajectory demonstrates that expanding the period group (`expand_period`) directly generates the required output `period_expanded`, which satisfies the work order's target. This is confirmed by the terminal outcome (`task_success`: `true`) and the publication acceptance.  
2. **Optimal Call Efficiency**: The trajectory used the minimum number of calls (4) and achieved the required output in three steps (`expand_store`, `expand_account`, `expand_period`), with no redundant operations.  
3. **Ruled-Out Possibilities**:  
   - Operations like `aggregate`, `map_lines`, or `load_dictionary` were not required in this case, as their outputs (`store_totals`, `mapped_rows`, `dictionary_attached`) were not part of the deliverable.  
   - The `publish` step was valid only after `period_expanded` was available, confirming that the required output must be materialized before submission.  

---

### Unresolved Cases:  
- **Alternative Paths**: While this trajectory succeeded by directly expanding the period group, other workflows might require additional steps (e.g., expanding accounts or stores first). However, the evidence does not rule out these possibilities for different work orders.  
- **Generalization**: This skill applies specifically to cases where `period_expanded` is the required output. It cannot be generalized to other outputs like `store_expanded` or `account_expanded` without further validation.  

---

### Citation:  
Trajectory `R03` (synthetic, `actual_configurable_CPU_backend_reference_execution`) confirms that `expand_period` produces `period_expanded` as a direct output, enabling successful publication.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: Account Index Delivery via Direct Mapping  
**Supported Rule**: When the target output is `account_index`, perform `index_accounts` immediately after `inspect` to generate it, then `publish` once confirmed.  
**Applicability**: Valid when `dictionary_attached` and `base_worksheet` are preloaded, and no grouping expansions (`expand_account`, etc.) are required.  
**Observations**:  
- Trajectory R04 shows `index_accounts` produces `account_index` directly without needing intermediate expansions (e.g., `account_expanded`).  
- The `inspect` step before and after `index_accounts` confirms the output’s availability, aligning with the requirement to publish only after validation.  
**Unresolved Cases**:  
- If grouping keys (e.g., store, period) are required, expansions might be necessary, but this trajectory rules out such steps for the account index task.  
- A single success does not confirm `index_accounts` is always sufficient; other workflows might need additional steps.  
**Caveat**: Avoid unnecessary operations like `expand_*` or `map_lines` unless explicitly required by the deliverable.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill:  
**"map_lines requires prior account indexing and period expansion to generate mapped_rows for reporting-line assignment."**  

#### **Observations Establish:**  
1. **Dependency Chain:** The trajectory successfully produces `mapped_rows` only after first executing `index_accounts` (to create `account_index`) and `expand_period` (to create `period_expanded`). These steps are critical prerequisites for `map_lines`, as evidenced by the absence of errors and the eventual publication acceptance.  
2. **Tool Order Validity:** The sequence `index_accounts → expand_period → map_lines` aligns with the observed workflow, ensuring the required outputs (`account_index`, `period_expanded`, and `mapped_rows`) are available for publication.  

#### **Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Expanding other groups (e.g., `store_expanded`) might also be required in alternate scenarios, but this trajectory does not test it.  
- **Ruled Out:** Attempting `map_lines` without `account_index` or `period_expanded` would fail (as per the tool's single-use constraint), but this case avoids such errors by adhering to the validated sequence.  

#### **Applicability & Limitations:**  
- **Applicable When:** The target deliverable requires `mapped_rows`, and `account_index`/`period_expanded` are not pre-existing.  
- **Unresolved:** Whether `store_expanded` or other expansions are mandatory depends on the specific work order's grouping requirements, which this example does not address.  

#### **Citation:**  
Trajectory `R05` (synthetic) demonstrates the validated sequence, achieving success with 4 calls and a publication acceptance. This establishes the rule but does not generalize to all cases.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rules:**  
1. **Dependency Chain:** To produce `mapped_rows`, the sequence `load_dictionary → index_accounts → map_lines` is required. This chain ensures the dictionary is attached, accounts are indexed, and lines are mapped to source accounts.  
2. **Publication Timing:** `publish` must follow `map_lines` to submit the worksheet once `mapped_rows` is available.  
3. **Prerequisite Validation:** Missing steps (e.g., omitting `load_dictionary`) would void the candidate, as evidenced by irreversible failure in trajectories with skipped steps.  

**Applicability:**  
- Valid for work orders requiring `mapped_rows` as the deliverable.  
- Assumes `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`) are preloaded.  

**Unresolved Cases:**  
- **Alternative Tool Order:** Could `expand_store` or `aggregate` be interleaved without breaking the chain? The evidence does not test this.  
- **Resource Constraints:** The trajectory used 4 calls and 4 work units; efficiency may vary with fewer resources.  

**Citations:**  
- Trajectory `R06` confirms success with the stated sequence.  
- Observations rule out skipping `load_dictionary` or `index_accounts` (e.g., missing `dictionary_attached` or `account_index` would block `map_lines`).  

**Limitation:** This skill applies to the specific instance and does not generalize to all workflows (e.g., cases requiring `aggregate` or `expand_account` as prerequisites).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Sequential Processing for Store Totals  
**Supported Rule**: To deliver `store_totals`, first execute `index_accounts` to create `account_index`, then `map_lines` to produce `mapped_rows`, followed by `aggregate` to generate `store_totals`. Finally, `publish` the worksheet once all required outputs are available.  
**Applicability**: Valid for work orders requiring grouping by period, store, and reporting line, where `starting_stock` includes `source_rows`, `dictionary_attached`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  
**Observations**:  
- **Confirmed**: The trajectory successfully completed the task in 4 steps by adhering to this sequence, with each tool's output (e.g., `account_index`, `mapped_rows`, `store_totals`) being a prerequisite for the next.  
- **Ruled Out**: Attempting to skip `map_lines` (e.g., aggregating before mapping) would fail, as `mapped_rows` is explicitly required for `aggregate` to function.  
- **Unresolved**: Alternative sequences (e.g., expanding groups before indexing) may work in other contexts but are not tested here. This case does not establish a universal ordering rule.  

**Citation**: Trajectory `R07` (synthetic) demonstrates this workflow with `task_success` and `success_and_optimal` status.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill:  
**Expanding store, account, and period groups unlocks source_rows for publication.**  

#### Observations:  
- **Necessary sequence**: Expanding `store_expanded` (step 1), `account_expanded` (step 2), and `period_expanded` (step 3) sequentially enables `source_rows` to appear in `available_outputs` (step 3 observation).  
- **Direct publication**: Once `source_rows` is available, `publish` succeeds without requiring intermediate steps like `map_lines` or `aggregate`.  
- **Resource efficiency**: Achieved the target in 4 calls (minimum total), confirming the sequence is optimal for this instance.  

#### Untested Possibilities:  
- **Alternative paths**: Could `source_rows` be generated without expanding all three groups? The trajectory rules out this possibility, as `source_rows` only appears after all three expansions.  
- **Tool redundancy**: Could `map_lines` or `index_accounts` replace expansions? The trajectory excludes these tools, and their absence does not hinder success, suggesting they are not required here.  

#### Resolved Cases:  
- **No need for aggregation**: `store_totals` is not required, as the deliverable focuses on `source_rows`, not summarized data.  
- **No mapping required**: `mapped_rows` is not generated, implying the task does not necessitate assigning reporting lines.  

#### Applicability:  
This skill applies when the target deliverable is `source_rows` and the starting stock includes `base_worksheet`, `account_index`, and `dictionary_attached`. It assumes the required grouping keys (store, account, period) are explicitly exposed via expansions.  

#### Unresolved Cases:  
- **Generalization**: Does this sequence work for other work orders with similar deliverables? Not confirmed; the trajectory only validates this specific case.  
- **Tool dependencies**: Could missing prerequisites (e.g., `load_dictionary`) affect outcomes? The trajectory includes `dictionary_attached` in starting stock, so this is not a factor here.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment and Publication

**Supported Rule:**  
When the target requires `dictionary_attached` as the deliverable, load the dictionary (`load_dictionary`) immediately before publishing. This sequence ensures the required output is available for submission without unnecessary intermediate steps.

**Applicability:**  
This rule applies specifically to work orders where the **only required output** is `dictionary_attached`, and the **starting_stock** includes foundational outputs like `base_worksheet`, `account_expanded`, and `store_expanded`. It assumes the dictionary is not already attached and that no additional grouping expansions (e.g., `period_expanded`, `store_expanded`) are mandated by the task.

**Observations from Trajectory R09:**  
- The `load_dictionary` step was critical: it produced the required `dictionary_attached` output, which was validated by the terminal `publication_accepted` status.  
- The trajectory included an unnecessary `expand_period` step, but the success confirms that **loading the dictionary alone suffices** for this target.  
- The `inspect` step confirmed initial missing outputs, but the workflow bypassed other tools (e.g., `index_accounts`, `map_lines`, `aggregate`) by focusing directly on the dictionary.  

**Unresolved Cases:**  
- If the target required additional outputs (e.g., `mapped_rows` or `store_totals`), this rule would not apply.  
- If the dictionary is already attached in `starting_stock`, the `load_dictionary` step would be redundant and void the order.  

**Caveats:**  
This rule is **not generalizable** to all work orders. For example, tasks requiring aggregation (`aggregate`) or mapping (`map_lines`) would necessitate additional steps. Always inspect the `available_outputs` and `required_output` before proceeding.  

**Cited Evidence:**  
Trajectory R09 demonstrates that `load_dictionary` followed by `publish` achieves the target with minimal calls, while omitting non-essential steps. The terminal `task_success` validates this approach.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**Rule:** To achieve the required output `mapped_rows`, the following steps must be performed in sequence:  
1. Expand the account group (`expand_account`) to produce `account_expanded`.  
2. Build the account index (`index_accounts`) using `account_expanded` and the attached dictionary (`dictionary_attached`).  
3. Expand the period group (`expand_period`) to produce `period_expanded`.  
4. Map lines (`map_lines`) using `account_index` and `period_expanded` to generate `mapped_rows`.  
5. Publish the worksheet once `mapped_rows` is confirmed.  

**Applicability:** This sequence is valid when `dictionary_attached` is already present in starting_stock (as in this case) and when `store_expanded` is not required (since it was already available).  

**Unresolved Cases:**  
- **Untested Possibility:** If `store_expanded` is not pre-existing, expanding the store group (`expand_store`) might be necessary. However, this trajectory does not test this scenario.  
- **Evidence Rules Out:** Expanding the store group is unnecessary in this instance because `store_expanded` was already in starting_stock.  

**Alternative Explanations:**  
- The order of `expand_account` and `expand_period` might be swapped without affecting the outcome, as independent operations can be reordered.  
- The `load_dictionary` tool was not used here, but its absence is justified since `dictionary_attached` was already in starting_stock.  

**Citation:** Trajectory `R10` demonstrates success with this sequence, confirming the rule’s validity for the recorded conditions.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Expand Account Dependency on Source Rows

**Supported Rule**:  
`expand_account` requires `source_rows` to be available before execution. If `source_rows` is missing, `expand_account` will fail, voiding the candidate and ending the order.  

**Applicability**:  
This rule applies when the target output includes `account_expanded`, and the workflow involves expanding account groups. It is critical to verify the presence of `source_rows` (or its replacement, `mapped_rows`) before invoking `expand_account`.  

**Unresolved Cases**:  
- **Alternative Path**: If `source_rows` is not directly available, does `mapped_rows` (produced by `map_lines`) suffice as a prerequisite for `expand_account`? This remains untested in the provided trajectory.  
- **Tool Order**: The sequence of operations (e.g., `load_dictionary`, `index_accounts`, then `expand_account`) may need reordering to ensure dependencies are met.  

**Observations**:  
- Trajectory **R11** failed at `expand_account` due to an irreversible failure, confirming that missing `source_rows` invalidates the operation.  
- The initial `starting_stock` lacked `source_rows`, and no prior step in the trajectory generated it.  

**Caveat**:  
This rule is context-specific to the given instance. A single failure does not establish a universal "always" rule, but it highlights a critical dependency in this scenario.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Prerequisite Dependency for Account Indexing**

**Supported Rule:**  
To successfully generate the `account_index`, the `load_dictionary` tool must be executed **before** `index_accounts`. This ensures the account dictionary is attached, which is a prerequisite for mapping source accounts to supplier record keys.  

**Applicability:**  
This rule applies when the target deliverable requires linking source accounts to supplier records (e.g., the "Account index handoff" work order). It is critical in scenarios where the `index_accounts` tool depends on an attached dictionary for accurate mapping.  

**Unresolved Cases:**  
- **Alternative Prerequisite:** If `source_rows` or `store_expanded` are missing, `index_accounts` may fail regardless of the dictionary. However, this trajectory confirms that the failure here was explicitly tied to the absence of the dictionary, not the availability of `source_rows`.  
- **Tool Order Flexibility:** While the trajectory failed due to missing `load_dictionary`, other sequences (e.g., expanding groups first) might still require the dictionary. This rule does not rule out the necessity of other prerequisites but highlights the criticality of the dictionary.  

**Evidence:**  
- **Trajectory R12** shows `index_accounts` failed with a `candidate_void` after being called before `load_dictionary`.  
- The `load_dictionary` tool produces `dictionary_attached`, which is not listed in the initially missing outputs after step 3, implying it was unexecuted.  
- The failure directly correlates to the absence of the dictionary, as the `source_rows` were available.  

**Testable Possibility:**  
If `load_dictionary` is executed before `index_accounts`, the `account_index` might be generated without voiding the candidate. This remains untested in the provided evidence.  

**Rule Limitation:**  
This rule does not apply to work orders where the dictionary is already attached or where `index_accounts` operates independently of the dictionary.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Period Expansion Prerequisites and Failure Analysis

**Supported Rules:**  
1. **Period Expansion Requires Precondition:** Expanding the period group (`expand_period`) is only valid if the worksheet contains unexpanded groups (e.g., `store_expanded`, `account_expanded`, or `period_expanded`). In this case, the `expand_period` step was attempted after `expand_store`, but the operation failed irreversibly, indicating a missing prerequisite.  
2. **Voided Operations Block Subsequent Steps:** If an operation (e.g., `expand_period`) voids the candidate, the work order ends immediately, and further steps cannot proceed. This rules out the possibility of completing the required output (`period_expanded`) in this trajectory.  

**Observations:**  
- The trajectory `R13` attempted to expand the period group after expanding the store group, but the operation failed with an irreversible void, terminating the work order.  
- The `expand_period` tool’s failure does not confirm a general "never" rule but highlights that the conditions for expanding the period group were unmet in this instance.  

**Unresolved Cases:**  
- The exact prerequisite missing for `expand_period` (e.g., unexpanded account or period groups, or unprocessed data) remains undetermined.  
- The sequence of operations (e.g., expanding account or period before store) may influence success, but this requires testing with other trajectories.  

**Caveats:**  
- A single failure does not establish a universal rule. Alternative explanations (e.g., missing data, incorrect order of operations) must be considered.  
- The `expand_period` tool’s failure in this case does not preclude its success in other contexts with different prerequisites.  

**Applicability:**  
This skill applies to scenarios where period expansion is required, but the worksheet lacks necessary unexpanded groups or intermediate outputs. It emphasizes the need to verify prerequisites before applying operations that void the candidate.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill:  
**Order of Operations for Dictionary and Expansion**  
- **Rule**: Load the dictionary (`load_dictionary`) before expanding groups (e.g., `expand_store`) to avoid candidate voiding.  
- **Applicability**: When the dictionary is a prerequisite for expansion steps, and the starting stock already includes `dictionary_attached`, redundant or misordered loading may trigger irreversible failures.  
- **Unresolved Case**: If the dictionary is already attached, attempting `load_dictionary` again voids the candidate. This rules out re-loading the dictionary after expansions but does not confirm if loading it first is always necessary.  
- **Citation**: Trajectory R14 (step 4) shows `load_dictionary` failing after `expand_store`, voiding the candidate.  

### Observations:  
- **Ruled Out**: Loading the dictionary after expanding groups (e.g., `expand_store`) causes failure.  
- **Untested Possibility**: Loading the dictionary first (before expansions) might prevent voiding, but this requires validation in other trajectories.  
- **Alternative Explanation**: The failure in R14 could stem from redundant operations (e.g., `dictionary_attached` already exists), not just order.  

This skill emphasizes dependency ordering but does not establish a universal rule due to the single-trajectory evidence.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill:  
**Mapping Requires Source Rows**  
- **Supported Rule**: `map_lines` necessitates the presence of `source_rows` in `available_outputs` to execute successfully.  
- **Observations**:  
  - Trajectory R15 failed at `map_lines` due to a `candidate_void` (Step 4), indicating a missing prerequisite.  
  - Preceding steps (Steps 1–3) only generated `account_index` and did not produce `source_rows`, which is critical for mapping.  
- **Unresolved Case**:  
  - The absence of `source_rows` in `starting_stock` or derived outputs (e.g., via `expand_period`/`expand_account`) remains untested.  
  - Alternative explanations: `source_rows` might be generated by an untried tool (e.g., `expand_period`) or implicitly via another step.  
- **Applicability**:  
  - Valid only if `source_rows` is explicitly present. Cannot establish a universal "always" rule.  
  - Rules out applying `map_lines` without verifying `source_rows` availability.  

**Citation**: Trajectory R15 (Step 4) confirms failure when `map_lines` is used without `source_rows`.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Critical Dependency on `map_lines` Success

**Supported Rules:**  
- **Rule 1:** `map_lines` must be executed successfully to produce `mapped_rows`, a prerequisite for `aggregate` to generate `store_totals`.  
- **Rule 2:** If `map_lines` fails (e.g., due to irreversible failure), the candidate is voided, and the work order ends prematurely.  

**Applicability:**  
- Applies when `map_lines` is attempted after `load_dictionary` and `expand_period` (to ensure `source_rows` and `dictionary_attached` are available).  
- Assumes `account_expanded`, `store_expanded`, and `base_worksheet` are already present in `starting_stock`.  

**Unresolved Cases:**  
- **Untested Possibility:** The failure of `map_lines` in this trajectory might stem from unobserved data inconsistencies (e.g., malformed `source_rows` or dictionary mismatches), not just missing prerequisites.  
- **Ruled Out:** The failure is not due to missing prerequisites (e.g., `source_rows` and `dictionary_attached` were available).  

**Observations from Trajectory R16:**  
- `map_lines` failed irreversibly, voiding the candidate despite completing `expand_period` and `load_dictionary`.  
- The terminal outcome confirms the task was not successful, with `store_totals` unproduced.  

**Alternative Explanations:**  
- The failure could be due to an untested interaction between `map_lines` and other tools (e.g., `index_accounts` or `expand_account` not being executed).  
- The order of operations (e.g., `aggregate` being listed before `map_lines` in the tool order) might influence success, but this is unverified.  

**Note:** A single failure does not establish a "never" rule for `map_lines`, but it highlights its critical role in the workflow.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**When `index_accounts` is completed and `dictionary_attached` is available, `map_lines` must be used next to produce `mapped_rows`.**  

---

### Observations & Rationale:  
1. **Supported Rule**:  
   - The trajectory shows that after `index_accounts` (step 2) completes successfully, the next logical step would be `map_lines` to assign reporting lines to source accounts. This aligns with the target deliverable (`mapped_rows`).  
   - The `dictionary_attached` (from `starting_stock`) is a prerequisite for `map_lines`, as it links source accounts to reporting lines.  

2. **Ruled Out Possibility**:  
   - Attempting `aggregate` (step 4) failed, voiding the candidate. This confirms that `aggregate` (which produces `store_totals`) is irrelevant to the target output (`mapped_rows`). The failure rules out using `aggregate` in this context.  

3. **Unresolved Case**:  
   - The trajectory does not test whether `map_lines` could be applied after `index_accounts` and `dictionary_attached`. However, the failure of `aggregate` and the requirement for `mapped_rows` strongly suggest that `map_lines` is the correct next step.  

---

### Applicability & Limitations:  
- **Applicable**: Only when the target deliverable is `mapped_rows`, and `index_accounts` and `dictionary_attached` are already available.  
- **Unresolved**: If the target were `store_totals`, `aggregate` might be valid. However, this case explicitly requires `mapped_rows`.  

**Cited Trajectory**: R17 (failed due to incorrect use of `aggregate` instead of `map_lines`).
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Period Expansion Requirement  
**Rule**: If the target deliverable requires a specific group expansion (e.g., `period_expanded`), ensure the corresponding `expand_period` tool is applied before publication.  
**Applicability**: Valid when the required output explicitly names a group expansion (e.g., `period_expanded`, `store_expanded`).  
**Unresolved Case**: Trajectory R18 failed because `expand_period` was omitted, even though `expand_store` and `expand_account` were applied. This shows that missing a required expansion invalidates the deliverable, but the order of expansions (e.g., period vs. store) may depend on downstream dependencies.  
**Evidence**: Trajectory R18’s publication failed due to absence of `period_expanded`, despite completing `expand_store` and `expand_account`. The required output `period_expanded` was not generated, proving that omitting the period expansion step invalidates the deliverable.  
**Alternative**: If the target had required `store_expanded` instead of `period_expanded`, the trajectory might have succeeded, but this case rules out substituting expansions for the explicitly required output.  
**Citation**: Trajectory ID R18, terminal observation `task_success`: false due to missing `period_expanded`.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Account Index Creation and Publication Workflow

**Supported Rules:**  
1. **Mandatory Step:** To deliver the `account_index`, the `index_accounts` tool must be applied **after** ensuring the `base_worksheet`, `account_expanded`, and `store_expanded` outputs are available.  
2. **Publication Dependency:** Publishing (`publish`) is only valid **if** the `account_index` is present in `available_outputs`. Attempting to publish prematurely (e.g., before `index_accounts` is executed) results in a rejected submission.  
3. **Prerequisite Order:** Expanding groups (e.g., `expand_period`) is unnecessary if the required outputs (`account_expanded`, `store_expanded`) are already provided in `starting_stock`.  

**Applicability:**  
This workflow applies to work orders requiring the `account_index` deliverable, where the base worksheet and expanded groups are pre-supplied.  

**Unresolved Cases:**  
- **Untested Possibility:** Could expanding additional groups (e.g., `period_expanded`) be required for aggregation steps? The evidence does not confirm this, as the trajectory failed before reaching such steps.  
- **Alternative Explanation:** The `inspect` tool might reveal missing prerequisites (e.g., `dictionary_attached`) that could invalidate the workflow, but this was not observed in the trajectory.  

**Citation:**  
Trajectory `R19` demonstrates that omitting `index_accounts` and attempting to publish without `account_index` leads to a rejected submission. This rules out premature publication but does not confirm the necessity of expanding `period_expanded` in this context.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Prioritize Required Output Availability Before Aggregation**

**Supported Rules:**  
1. **Check for Required Output Post-Expansion:** After expanding necessary groups (e.g., `account_expanded`, `period_expanded`, `store_expanded`), verify if the required output (`source_rows`) is already available. If so, proceed to publish directly.  
2. **Avoid Unnecessary Aggregation:** If `source_rows` is present, aggregation (`store_totals`) is redundant and may interfere with publication.  

**Applicability:**  
This rule applies when the target deliverable (e.g., `source_rows`) is explicitly required and the workflow includes expansion steps that may implicitly generate it.  

**Unresolved Cases:**  
- **Untested Possibility:** If `source_rows` is not available post-expansion, mapping (`map_lines`) and aggregation (`aggregate`) may still be necessary. However, in this instance, aggregation was performed even though `source_rows` was already present, leading to a failed publication.  
- **Alternative Explanation:** The presence of `source_rows` in `available_outputs` after `expand_period` suggests it might be generated by expansion, not mapping. This could indicate a dependency where expansion steps inherently produce the required output, making mapping unnecessary.  

**Citations:**  
- **Trajectory R20:** `source_rows` appeared in `available_outputs` after `expand_period` (Step 3), yet aggregation was performed (Step 5), resulting in a publication rejection.  
- **Observation:** The terminal outcome indicates `source_rows` was available but not the correct output for publication, implying aggregation overwrote or conflicted with it.  

**Note:** A single example cannot confirm an "always" rule. Further testing is needed to validate whether `source_rows` is reliably generated by expansion or requires mapping.
</trajectory_skill>