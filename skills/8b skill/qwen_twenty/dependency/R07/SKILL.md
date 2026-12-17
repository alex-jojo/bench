<trajectory_skill id="R01">


### Provisional Skill: Direct Period Expansion for Deliverable Submission

**Supported Rule:**  
If the required output is `period_expanded` and the base worksheet is available, expanding the period group directly (`expand_period`) followed by publication (`publish`) satisfies the deliverable without additional steps.  

**Applicability:**  
This rule applies specifically to work orders requiring `period_expanded` as the sole mandatory output, where the base worksheet already contains the necessary data structure. It assumes no dependencies on other outputs like `account_index` or `mapped_rows`.  

**Unresolved Cases:**  
- **Alternative Explanation:** The base worksheet might have implicitly contained period data, making expansion redundant. However, the evidence confirms that `expand_period` was explicitly required to materialize the key.  
- **Untested Possibility:** If multiple grouping expansions (e.g., `store_expanded`) were needed, this rule would not apply. The trajectory does not address such scenarios.  

**Citation:**  
Trajectory `R01` demonstrates that `expand_period` produced `period_expanded`, enabling successful publication with minimal steps. The terminal outcome validates this path, but it cannot generalize to all cases (e.g., orders requiring aggregated outputs like `store_totals`).  

**Constraint:**  
This rule is provisional and does not preclude scenarios requiring intermediate steps (e.g., dictionary loading or mapping). It is valid only for the specific conditions observed in this instance.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Account Expansion for Required Output

**Supported Rule**:  
If the required output is `account_expanded`, expanding the account group directly produces it, enabling publication. This is valid when the worksheet already contains the base batch and dictionary, and no other grouping expansions are needed.  

**Applicability**:  
This rule applies in cases where the target deliverable explicitly requires `account_expanded` and the worksheet includes the prerequisite `base_worksheet` and `dictionary_attached`. The trajectory demonstrates that expanding the account group (step 3) directly satisfies the required output, making further expansions (e.g., `period_expanded`, `store_expanded`) unnecessary for this specific task.  

**Unresolved Cases**:  
- **Untested Possibility**: Expanding additional groups (e.g., period or store) might be required in other workflows if the deliverable depends on aggregated data (e.g., `store_totals`).  
- **Evidence Rules Out**: In this instance, the successful publication occurred without needing `aggregate`, `map_lines`, or other tools, indicating that the required output was achieved independently of these steps.  

**Observations**:  
- Trajectory `R02` confirms that `expand_account` produces `account_expanded` (step 3), which was sufficient for publication (step 4).  
- The terminal outcome (`task_success`: true) validates that the workflow met the deliverable requirements without unnecessary steps.  

**Note**: This skill is context-specific to the "Account handoff" task and does not generalize to all work orders. Alternative paths (e.g., using `map_lines` or `aggregate`) may exist but are not required here.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Store Expansion Dependency  
**Rule**: To achieve the required output `store_expanded`, the trajectory mandates expanding the `period` and `account` groups **before** expanding the `store` group. This sequence ensures the necessary prerequisites are met for the `store_expanded` output to become available.  

**Applicability**:  
- **Established by Observations**: In trajectory R03, expanding `period` (Step 1), then `account` (Step 2), and finally `store` (Step 3) directly leads to `store_expanded` being available for publication (Step 4). The success of this sequence validates the dependency.  
- **Untested Possibility**: Alternative sequences (e.g., expanding `store` before `period` or `account`) might work in other contexts, but this evidence does not confirm or deny their validity.  
- **Evidence Rules Out**: Attempting to publish without first expanding `period` or `account` would fail, as these outputs are prerequisites for `store_expanded` (observed in the initial `initially_missing_outputs` list).  

**Unresolved Cases**:  
- If the worksheet already contains expanded `period` or `account` groups, the sequence might be shortened, but this scenario is not tested here.  
- The necessity of expanding `period` and `account` before `store` depends on the worksheet’s structure, which may vary across instances.  

**Citation**: Trajectory R03 (ID: R03) demonstrates the validated sequence, while the `initially_missing_outputs` list confirms the prerequisites.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Direct Index Generation with Pre-Attached Dictionary

**Supported Rule:**  
If the `dictionary_attached` output is already present and the `base_worksheet` is available, the `index_accounts` tool can be applied directly to produce the required `account_index` output. This eliminates the need for intermediate expansions (e.g., `expand_account`, `expand_period`, etc.) or mapping steps (e.g., `map_lines`) in this specific configuration.

**Applicability:**  
This rule applies **only** when:  
1. The `dictionary_attached` output is in the `starting_stock` (or generated via `load_dictionary`).  
2. The `base_worksheet` is present as the foundational input.  
3. The deliverable explicitly requires the `account_index` output (e.g., "batch index linking source accounts to supplier record keys").  

**Unresolved Cases:**  
- **Alternative Paths:** If the `dictionary_attached` is not pre-attached, `load_dictionary` would be required first, adding an extra step.  
- **Complex Groupings:** If the deliverable required aggregated totals (`store_totals`) or expanded groups (`store_expanded`), additional tools like `aggregate` or `expand_store` would be necessary.  
- **Mapping Dependencies:** If the deliverable required `mapped_rows` (e.g., linking postings to reporting lines), `map_lines` would need to precede `index_accounts`.  

**Evidence-Based Exclusions:**  
- The trajectory **rules out** the need for `expand_*` tools or `map_lines` in this case, as the `account_index` was directly generated without them.  
- The `inspect` step was used twice to confirm the presence of `account_index` before publication, establishing that the output was valid and complete.  

**Caveat:**  
This rule is **not generalizable** to all scenarios. For example, if the `dictionary_attached` were missing or the deliverable required additional processing (e.g., aggregation or expansion), the workflow would differ.  

**Trajectory Reference:**  
- **ID:** R04  
- **Observation:** The `index_accounts` tool produced the required `account_index` output in a single step, validated by the terminal `task_success` and `publication_accepted` status.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill:  
**Sequence of Operations for Generating Mapped Rows**  
To fulfill the deliverable "mapped_rows," the following steps are required in this instance:  
1. **Index Accounts** (`index_accounts`) to produce `account_index`, establishing a link between source accounts and supplier records.  
2. **Expand Store** (`expand_store`) to generate `store_expanded` and unlock `source_rows`, which are prerequisites for mapping.  
3. **Map Lines** (`map_lines`) to assign reporting lines to original postings, producing `mapped_rows`.  
4. **Publish** (`publish`) to submit the worksheet once `mapped_rows` is achieved.  

**Observations Establish:**  
- The sequence `index_accounts → expand_store → map_lines → publish` is optimal and necessary for this instance, as skipping any step (e.g., omitting `expand_store`) would leave missing prerequisites (e.g., `source_rows`).  
- The terminal success (`task_success: true`) confirms that this sequence meets the required output (`mapped_rows`) within the minimum call count (4).  

**Untested Possibility vs. Rules Out:**  
- **Untested:** Alternative sequences (e.g., expanding accounts/periods first) might work in other contexts, but this trajectory rules out such paths for this specific deliverable.  
- **Rules Out:** Skipping `index_accounts` or `expand_store` would fail due to missing prerequisites (e.g., `account_index` or `source_rows`), as evidenced by the irreversible failure consequences in the tool descriptions.  

**Reservations:**  
A single instance cannot confirm this sequence is universally optimal. For example, if `source_rows` were already available, `expand_store` might be unnecessary. However, the evidence here validates the sequence as necessary for the recorded conditions.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rule**: To fulfill a "mapped_rows" deliverable requiring reporting-line assignment, the sequence **load_dictionary → index_accounts → map_lines → publish** is valid and optimal. This sequence ensures prerequisite outputs (dictionary_attached, account_index) are available before mapping, enabling successful publication.  

**Applicability**:  
- **Required**: The starting_stock must include `source_rows`, and the worksheet must already contain `base_worksheet`, `account_expanded`, `period_expanded`, and `store_expanded`.  
- **Excludes**: Skipping `load_dictionary` or `index_accounts` would void the candidate (as observed in trajectory R06, where missing prerequisites trigger irreversible failure).  

**Unresolved Cases**:  
- **Alternative Orderings**: The evidence does not test whether `expand_*` operations (e.g., `expand_store`) could be reordered independently.  
- **Parallelism**: The trajectory assumes linear processing, but the interface allows reordering "independent legal operations" (e.g., expanding multiple groups concurrently).  

**Citation**: Trajectory R06 demonstrates success with this sequence, achieving the target output in 4 calls. No failed steps or voided candidates occurred, confirming the validity of this workflow under the recorded conditions.  

**Note**: This rule applies to the specific instance and does not generalize to all scenarios (e.g., workflows requiring aggregation or dictionary detachment).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Sequential Processing for Store Totals  
**Supported Rules:**  
1. **Index Accounts First:** `index_accounts` must precede `map_lines` to establish the batch index required for mapping.  
2. **Map Lines Before Aggregation:** `map_lines` must occur before `aggregate` to ensure mapped rows are available for grouping.  
3. **Aggregate to Produce Totals:** `aggregate` is necessary to generate `store_totals` from mapped data.  
4. **Publish Final Output:** `publish` is the final step to submit the worksheet when `store_totals` are available.  

**Applicability:**  
This sequence applies when the target deliverable is `store_totals`, and the starting_stock includes `source_rows`, `dictionary_attached`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  

**Unresolved Cases:**  
- **Alternative Orderings:** A different sequence (e.g., `aggregate` before `map_lines`) would fail due to missing prerequisites (e.g., `mapped_rows`).  
- **Missing Prerequisites:** If `account_index` or `mapped_rows` are absent, aggregation cannot proceed.  
- **Resource Constraints:** If work units are insufficient, steps may fail, but this trajectory used 4 calls (optimal).  

**Cited Evidence:**  
Trajectory R07 demonstrates success with this sequence, validating the dependency chain. No conflicting observations exist in this synthetic case.  

**Note:** This skill is provisional and applies only to the recorded conditions. Alternative explanations (e.g., parallel operations) are not tested here.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Unlocking Source Rows via Group Expansions

**Supported Rule**:  
When the required output is `source_rows`, expanding the outermost groups (`period`, `account`, `store`) in sequence (before publication) ensures the `source_rows` becomes available. This sequence unlocks the necessary data structure to meet the deliverable.

**Applicability**:  
Valid for cases where `source_rows` is a required output and the initial `starting_stock` includes `base_worksheet`, `account_index`, and `dictionary_attached`. The trajectory demonstrates that expanding `period`, `account`, and `store` groups directly enables `source_rows` without needing `map_lines` or `aggregate`.

**Unresolved Cases**:  
- **Alternative Explanation**: The `source_rows` might already exist in the `base_worksheet` but remain inaccessible until group expansions are applied. This is not explicitly confirmed by the tool descriptions.  
- **Edge Cases**: If `source_rows` requires mapping or aggregation (e.g., in other trajectories), this rule would not apply. The current example does not establish a universal dependency on group expansions for all scenarios.

**Cited Evidence**:  
Trajectory **R08** (synthetic) shows that expanding `period`, `account`, and `store` (steps 1–3) unlocks `source_rows` (step 3), enabling successful publication (step 4) with minimal calls. The evidence rules out the need for `map_lines` or `aggregate` in this case.  

**Reserve**:  
This rule is provisional and applies only to the observed conditions. Other workflows may require additional steps.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment as a Critical Precondition for Publication

**Supported Rule:**  
To achieve the target deliverable ("dictionary_attached"), the `load_dictionary` tool must be applied **before** the `publish` tool. This step is necessary to satisfy the required output, as evidenced by the trajectory where `load_dictionary` directly produced the needed output and enabled successful publication.

**Applicability:**  
This rule applies when the work order explicitly requires the `dictionary_attached` output. It is valid in scenarios where the base worksheet already includes the supplier's batch and the required dictionary is not preloaded. However, it does not establish an absolute order for other operations (e.g., expansions like `expand_store` or `expand_account`), which may be optional depending on the deliverable's requirements.

**Unresolved Cases:**  
- **Alternative Order:** The trajectory loaded the dictionary early, but the evidence does not rule out loading it later (as long as before publication). For example, if other operations (e.g., `map_lines` or `aggregate`) were performed first, `load_dictionary` could still be valid.  
- **Dependency Conflicts:** If `load_dictionary` is applied after an irreversible operation (e.g., `expand_store`), the candidate might be voided. However, this was not observed in the trajectory.  

**Observations from Trajectory R09:**  
- The `load_dictionary` step directly produced the required `dictionary_attached` output, which was confirmed in the observation.  
- Publication succeeded only after `dictionary_attached` was available, validating its necessity.  
- Other steps (e.g., `expand_store`) were performed but did not affect the critical path to the deliverable.  

**Caveats:**  
This rule is provisional and derived from a single example. It cannot generalize to all cases (e.g., workflows requiring multiple dictionaries or different output dependencies). Always verify prerequisites for tools like `load_dictionary` before publication.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**Mapping Requires Expansion and Indexing**  
To generate `mapped_rows`, the worksheet must first expand account and store groups (`account_expanded`, `store_expanded`), create an account index (`account_index`), and then apply `map_lines`. This sequence is necessary when `mapped_rows` is not pre-existing.  

### Observations:  
- **Established**: The trajectory (R10) successfully produces `mapped_rows` via `map_lines` after `account_expanded`, `account_index`, and `store_expanded` are available.  
- **Untested Possibility**: Could `period_expanded` (already present in starting_stock) influence mapping? The evidence does not rule this out, as the trajectory did not use it.  
- **Ruled Out**: Expanding period or other groups is unnecessary here, as the deliverable was achieved without them.  

### Applicability:  
This rule applies when `mapped_rows` is required and the prerequisites (`account_expanded`, `account_index`, `store_expanded`) are missing. It does not apply if `mapped_rows` is already available or if alternative grouping expansions (e.g., period) are explicitly needed.  

### Unresolved Cases:  
- Whether `period_expanded` is a redundant or required step in other contexts.  
- If `account_index` can be bypassed in scenarios where account mappings are pre-defined.  

**Citation**: Trajectory R10 demonstrates the sequence’s validity, but alternative paths remain possible.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Account Expansion Dependency  
**Rule**: The `expand_account` tool requires the presence of `source_rows` to proceed successfully.  
**Applicability**: This rule applies when `expand_account` is attempted after loading the dictionary (`dictionary_attached`) and indexing accounts (`account_index`), but before generating `source_rows` via `map_lines`.  
**Observations**:  
- In trajectory **R11**, `expand_account` failed with a `candidate_void` status after `index_accounts` succeeded, indicating a missing prerequisite (likely `source_rows`).  
- The initial `starting_stock` included `base_worksheet`, but `source_rows` were not generated, as `map_lines` was not executed in this trajectory.  
- The failure rules out the possibility of completing `expand_account` without `source_rows` or other untested dependencies (e.g., period/store expansions).  

**Unresolved Cases**:  
- The exact prerequisite for `expand_account` (e.g., `source_rows`, `period_expanded`, or `store_expanded`) remains undetermined.  
- The interaction between `map_lines` and `expand_account` is untested, as this trajectory did not attempt to generate `source_rows`.  

**Alternative Explanations**:  
- The failure could stem from an unlisted dependency (e.g., a missing output from an unexecuted tool like `expand_period`).  
- The `expand_account` tool might require a specific order of operations (e.g., expanding period/store groups first), which was not tested here.  

**Citation**: Trajectory **R11** (step 4) demonstrates that `expand_account` fails when `source_rows` are absent, supporting the dependency rule while leaving other possibilities unresolved.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Prerequisite Dependency for Account Indexing

**Supported Rule:**  
To successfully generate the `account_index`, the `dictionary_attached` output must be available prior to invoking the `index_accounts` tool. This is inferred from the failure in trajectory R12, where `index_accounts` was attempted without `dictionary_attached`, leading to a candidate void.  

**Applicability:**  
This rule applies when the target deliverable is `account_index` and the `dictionary_attached` output is not already present in the worksheet. It ensures that the batch index operation does not fail due to missing prerequisites.  

**Unresolved Cases:**  
- **Alternative Explanation:** If `dictionary_attached` were already present in the initial `starting_stock` (not explicitly listed), the failure might stem from another unobserved dependency. However, the trajectory explicitly lists `dictionary_attached` as initially missing, ruling this out in this instance.  
- **Untested Possibility:** The `index_accounts` tool might function without `dictionary_attached` in other contexts, but this trajectory’s failure confirms it is a critical prerequisite here.  

**Observation Cite:**  
Trajectory R12’s step 4 failed with `candidate_void` after attempting `index_accounts` without `dictionary_attached`, establishing the dependency.  

**Actionable Guidance:**  
Always check for `dictionary_attached` availability before invoking `index_accounts` to avoid irreversible failure. This aligns with the tool’s single-use constraint and the observed workflow breakdown.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Store Expansion Requires Account Expansion

**Supported Rules:**  
1. **Dependency Rule:** Expanding the store (`expand_store`) requires prior expansion of the account group (`expand_account`).  
   - **Applicability:** This rule applies when the `store_expanded` output is needed as a deliverable.  
   - **Evidence:** In trajectory R13, attempting `expand_store` after only `expand_period` resulted in a candidate void, indicating a missing prerequisite.  

2. **Order of Operations:**  
   - Expand the account group (`expand_account`) before expanding the store group (`expand_store`).  
   - Expand the period group (`expand_period`) as a separate step, but it is not sufficient on its own.  

**Unresolved Cases:**  
- The trajectory does not confirm whether other prerequisites (e.g., `load_dictionary`, `index_accounts`, or `map_lines`) are required for `expand_store`.  
- The failure could also depend on the state of the worksheet (e.g., missing `source_rows` or unprocessed mappings).  

**Caveats:**  
- A single failure (R13) does not establish a universal rule. For example, `expand_store` might succeed if `account_expanded` is already present, but this case lacked it.  
- Alternative explanations (e.g., insufficient work units, incorrect tool arguments) are not ruled out but are less likely given the observed void.  

**Citation:** Trajectory R13 (step 4) rules out `expand_store` without `account_expanded`, while step 2 confirms `expand_period` succeeds independently.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Dictionary Attachment Redundancy  
**Rule:** If `dictionary_attached` is already present in `available_outputs`, attempting to call `load_dictionary` will void the candidate.  
**Applicability:** This applies when the initial `starting_stock` includes `dictionary_attached` and the workflow includes redundant `load_dictionary` steps.  
**Unresolved Cases:** If `dictionary_attached` is absent initially, `load_dictionary` may still be required. This instance only rules out redundancy, not absence.  
**Cited Evidence:** Trajectory R14 shows `load_dictionary` failed after `dictionary_attached` was already in `starting_stock`, voiding the candidate.  

**Alternative Explanations:**  
- The failure might stem from a tool-specific conflict (e.g., `load_dictionary` overwrites existing data).  
- The order of operations (e.g., expanding groups before loading the dictionary) could influence outcomes.  

**Tested vs. Untested:**  
- **Ruled Out:** Redundant `load_dictionary` steps are invalid when `dictionary_attached` exists.  
- **Untested:** Whether `load_dictionary` is mandatory if `dictionary_attached` is absent.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Dependency on `source_rows` for `map_lines`  
**Supported Rule**: The `map_lines` tool requires the `source_rows` output as a prerequisite. Its absence invalidates the operation, as demonstrated in trajectory **R15**, where attempting `map_lines` without `source_rows` caused an irreversible failure.  

**Applicability**: This rule applies when `map_lines` is used in workflows where `source_rows` is not already present in the worksheet. It is critical to verify the availability of `source_rows` before invoking `map_lines`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `source_rows` be implicitly generated by another tool (e.g., `expand_account` or `expand_period`) in different contexts?  
- **Evidence-Ruled Out**: In trajectory R15, `source_rows` was not available in the starting_stock or produced by prior steps, confirming that `map_lines` cannot execute without it.  

**Alternative Explanations**:  
- If `source_rows` is generated by an unlisted tool or process, this rule might not generalize. However, the failure in R15 explicitly rules out `map_lines` functioning without it.  

**Citation**: Trajectory R15 (step 4) shows `map_lines` failing due to missing `source_rows`, confirming the dependency.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Mapping Lines Requires Account Index**

**Supported Rule**:  
`map_lines` depends on the presence of `account_index` as a prerequisite. Without it, attempting to map lines voids the candidate, as observed in trajectory R16.

**Applicability**:  
This rule applies when the target deliverable includes mapped rows (`mapped_rows`) and the `account_index` is not already available in the worksheet. It is critical to perform `index_accounts` before `map_lines` to avoid irreversible failures.

**Unresolved Cases**:  
- **Alternative Prerequisite**: The failure in R16 could also stem from missing `source_rows` (initially missing in starting_stock). However, the terminal outcome explicitly rules out this possibility, as `source_rows` were listed as initially missing, and the failure was tied to the candidate being voided during `map_lines`.  
- **Tool Order Flexibility**: The trajectory’s listed tool order includes `index_accounts` but does not execute it. This suggests the tool order is not strictly enforced, but the dependency on `account_index` remains untested in other contexts.

**Citation**:  
Trajectory R16 (step 4) demonstrates that omitting `account_index` leads to a voided candidate, confirming the dependency. The failure does not support an "always" or "never" rule but establishes a necessary condition for `map_lines`.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**"If the required output is `mapped_rows`, then `map_lines` must be executed before `aggregate` to avoid premature aggregation. Applying `aggregate` without first producing `mapped_rows` voids the candidate, as evidenced by trajectory R17."**

---

### Observations & Rulings:  
1. **Established Rule**:  
   - The task requires `mapped_rows` (assigning reporting lines to source accounts).  
   - In trajectory R17, `map_lines` was **not** executed before `aggregate`, leading to a failed attempt to produce `store_totals` (via `aggregate`). This action voided the candidate, as the prerequisite `mapped_rows` was missing.  

2. **Ruled Out Possibility**:  
   - Using `aggregate` **before** `map_lines` is invalid for this task. The failure in R17 confirms that `aggregate` depends on `mapped_rows` (or its prerequisites) being available.  

3. **Unresolved Case**:  
   - **Possibility**: Could `aggregate` be valid in scenarios where `mapped_rows` is already present?  
   - **Alternative**: The task might require `aggregate` only if grouping by store is needed, but this is untested here. The evidence only shows that premature use of `aggregate` fails.  

---

### Applicability:  
- **Valid in**: Workflows where `map_lines` is completed before `aggregate`.  
- **Invalid in**: Workflows where `aggregate` is used without ensuring `mapped_rows` is available.  
- **Caveat**: This rule applies to the specific task requiring `mapped_rows`; other tasks might have different dependencies.  

**Trajectory Reference**: R17 (failed due to premature `aggregate` call).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Expand Store Group Before Publication**

**Supported Rules:**  
1. **Necessity of `expand_store`**: The required output `store_expanded` must be generated by explicitly calling `expand_store` before publication. This is inferred from the trajectory's failure to meet the deliverable due to missing `store_expanded` at publication.  
2. **Order of Operations**: Independent legal operations (e.g., `expand_period`, `expand_account`) can be reordered, but critical steps like `expand_store` must precede `publish` to satisfy the target deliverable.  

**Applicability:**  
- Applies when the target output explicitly requires `store_expanded` (e.g., work orders with `required_output": "store_expanded"`).  
- Valid when `expand_store` is not already present in `starting_stock` or previously executed steps.  

**Unresolved Cases:**  
- **Alternative Path**: Could `store_expanded` be derived indirectly (e.g., via `aggregate` or `map_lines`)? The evidence rules this out, as `store_expanded` is only produced by `expand_store`.  
- **Tool Reuse**: If `expand_store` is already performed by the supplier or during the order, it voids the candidate. This scenario is not tested in the trajectory.  

**Cited Evidence:**  
- Trajectory **R18** failed publication due to absence of `store_expanded` after `expand_period` and `expand_account` (steps 1–3).  
- `expand_store` is the sole tool producing `store_expanded` (per tool descriptions).  

**Untested Possibility:**  
- Could `store_expanded` be generated without `expand_store` via another tool? The evidence rules this out, as no other tool produces this output.  

**Note:** This skill does not establish an "always" rule but identifies a critical dependency for cases requiring `store_expanded`.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Account Index Creation Dependency

**Supported Rule:**  
To deliver the `account_index` output, the sequence must include:  
1. Expanding required groups (`expand_store`, `expand_account`, `expand_period`) to unlock source data.  
2. Building the batch index via `index_accounts` before publication.  
3. Validating available outputs via `inspect` to confirm prerequisites are met.  

**Applicability:**  
This rule applies when the target deliverable is `account_index` and the starting_stock includes `base_worksheet`, `account_expanded`, and `period_expanded`. It assumes the supplier’s batch is already present and unaltered.  

**Unresolved Cases:**  
- **Alternative Path:** If `account_expanded` is already available (as in this case), `expand_account` might be redundant. However, the trajectory’s failure suggests it is required to unlock `source_rows` for indexing.  
- **Order of Operations:** The trajectory’s premature `publish` (before `index_accounts`) caused rejection. This rules out `publish` as a valid step unless `account_index` is already present.  

**Evidence:**  
- Trajectory R19’s `publish` failed due to missing `account_index`, confirming that `index_accounts` is mandatory.  
- The `expand_store` step added `store_expanded`, but without `index_accounts`, the index could not be built.  

**Caveats:**  
- This rule does not generalize to deliverables requiring `mapped_rows` or `store_totals`, which depend on different tools (`map_lines`, `aggregate`).  
- A single failure (e.g., R19) cannot confirm an "always" rule; other trajectories might succeed with omitted steps.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Group Expansion and Mapping for Source Postings**

**Supported Rules:**  
1. **Expand Account and Store Groups First:**  
   - Expand `account_expanded` and `store_expanded` to unlock access to `source_rows` (initially missing) and ensure grouping keys for aggregation.  
   - **Observation:** In trajectory R20, `source_rows` became available after `expand_store`, indicating that expanding store groups is critical for accessing the required source data.  

2. **Map Lines to Assign Reporting Details:**  
   - Use `map_lines` to link original postings to their period, store, source account, and signed amount.  
   - **Observation:** `mapped_rows` was produced after `map_lines`, aligning with the deliverable requirement to "assign a reporting line to each original posting."  

3. **Avoid Unnecessary Aggregation:**  
   - Aggregation (`store_totals`) is not required if the deliverable only needs individual postings (`source_rows` or `mapped_rows`).  
   - **Observation:** Trajectory R20 included `aggregate` but failed to publish successfully, suggesting that aggregation might have been redundant or misaligned with the target output.  

**Applicability:**  
This skill applies when the deliverable requires individual source postings with detailed metadata (period, store, account, amount) rather than aggregated totals. It assumes the starting stock includes `base_worksheet`, `period_expanded`, and `dictionary_attached`.  

**Unresolved Cases:**  
- **Ambiguity in Aggregation Necessity:** If the deliverable requires both individual postings and totals, `aggregate` may be needed. However, in this case, the publication failure suggests it was unnecessary.  
- **Order of Operations:** While `expand_account` and `expand_store` are critical, the exact sequence (e.g., `expand_account` before `expand_store`) may vary depending on data structure.  

**Citations:**  
- Trajectory R20: `expand_store` unlocked `source_rows`, and `map_lines` produced `mapped_rows` (step 3–4).  
- Terminal feedback: Publication failed despite completing `mapped_rows` and `store_totals`, indicating potential misalignment with the deliverable's requirements.  

**Alternative Explanations:**  
- The publication rejection might stem from missing prerequisites (e.g., unprocessed `account_index` or unexpanded `period_expanded`), though these were already addressed in the trajectory.  
- The target may implicitly require both `mapped_rows` and `store_totals`, necessitating `aggregate` despite the deliverable's phrasing.  

This skill prioritizes direct mapping of source data while avoiding superfluous steps, ensuring minimal calls and alignment with the deliverable's explicit requirements.
</trajectory_skill>