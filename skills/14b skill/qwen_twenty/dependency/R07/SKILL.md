<trajectory_skill id="R01">


### Provisional Skill: Period Expansion for Materialization

**Supported Rule**:  
If the required output is `period_expanded` (as in this task's target "Period handoff"), **expanding the period group** using `expand_period` is necessary to materialize the period key on records. This action directly produces the required output and enables publication.

**Applicability**:  
- Confirmed by trajectory **R01**, where `expand_period` was applied to fulfill the `period_expanded` requirement.  
- The terminal success (`task_success: true`) and `correct_submission: true` validate that this step alone sufficed for the deliverable.  

**Untested Possibilities**:  
- Whether other operations (e.g., `expand_account`, `map_lines`) could also indirectly enable publication (not ruled out here, but unnecessary in this case).  
- Whether `inspect` calls could be omitted if the required output is already known (trajectory R01 used 2 inspects redundantly).  

**Unresolved Cases**:  
- No evidence rules out the need for additional steps in tasks requiring **multiple** expanded groups (e.g., `period_expanded` + `store_expanded`).  
- The example does not confirm whether `expand_period` is universally sufficient for all "period handoff" tasks (only that it worked here).  

**Observations from R01**:  
- `expand_period` (1 call) + `publish` (1 call) = **minimum 2 calls** (but trajectory used 4 due to redundant steps).  
- Redundant `inspect` calls and unused resources (e.g., `work_units: 6` remaining post-publication) indicate inefficiency.  

**Alternative Explanations**:  
- The supplier’s batch might already contain `period_expanded` (though not in this case, as it was initially missing).  
- The `inspect` tool might be useful for diagnosing missing prerequisites in more complex workflows.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Account Expansion for Materializing Source Accounts

**Supported Rule**:  
To fulfill a work order requiring `account_expanded` (materializing original source account codes), the `expand_account` tool must be applied. This operation directly produces the required output and is necessary for task success, as demonstrated in trajectory **R02** (steps 3 and 4).

**Applicability**:  
- **Required Output**: When the deliverable explicitly demands `account_expanded`, this step is critical.  
- **Prerequisites**: If the account group is nested under another group (e.g., period), expanding the outer group (e.g., `expand_period`) may be required first. In **R02**, `expand_period` was applied before `expand_account`, but this is not universally confirmed by the evidence.  

**Unresolved Cases**:  
- **Necessity of Period Expansion**: While **R02** included `expand_period`, the evidence does not confirm whether this is a general prerequisite or an instance-specific step. The task succeeded without further dependencies after `expand_account`, suggesting it may not always be required.  
- **Alternative Paths**: Other operations (e.g., `index_accounts`, `map_lines`) were not tested here and could potentially achieve similar outcomes in different configurations.  

**Observations from R02**:  
- `expand_account` directly generated `account_expanded`, meeting the work order's target.  
- `expand_period` was applied first but did not affect the final outcome's validity, indicating it may be context-dependent.  
- Publication succeeded only after `account_expanded` was available, confirming its role as the deliverable's core requirement.  

**Conclusion**:  
Always prioritize `expand_account` when `account_expanded` is required. Test whether outer group expansions (e.g., `expand_period`) are necessary in specific cases, as their relevance remains unproven by this trajectory.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Store Expansion for Deliverable Completion

**Supported Rule:**  
To fulfill a deliverable requiring `store_expanded`, the `expand_store` operation must be applied. Observations from trajectory **R03** confirm that after calling `expand_store`, the required output `store_expanded` appeared in `available_outputs`, enabling successful publication. This establishes that `expand_store` is a necessary prerequisite for materializing the store key on the worksheet.

**Applicability:**  
This rule applies when the target deliverable explicitly requires `store_expanded` (as in this case). The trajectory demonstrates that no other operations (e.g., `expand_period`, `expand_account`) were strictly required to achieve the deliverable, though they were executed in this instance. Independent operations may be reordered or omitted unless their outputs are explicitly needed for the deliverable.

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_store` alone suffice without prior expansions? The trajectory does not test this, as `expand_period` and `expand_account` were also called. However, the evidence does not rule out the possibility that those steps were unnecessary for this specific deliverable.  
- **Alternative Explanations:** The `expand_period` and `expand_account` steps might have been part of a broader workflow or standard practice, but their absence could be tolerated if the deliverable only depends on `store_expanded`.  

**Evidence-Ruled-Out Cases:**  
- The trajectory confirms that `store_expanded` cannot be achieved without first applying `expand_store`. Attempts to publish before this step would fail, as `store_expanded` is not present in the initial `available_outputs`.  

**Preserved Alternatives:**  
Other operations (e.g., `map_lines`, `aggregate`) may become necessary if the deliverable requires additional processing beyond `store_expanded`. This case does not address those scenarios.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Direct Indexing for Account Handoff

**Supported Rule**:  
When the deliverable requires an `account_index` and the worksheet already includes `dictionary_attached` in starting_stock, applying `index_accounts` directly produces the required output without needing prior expansions (e.g., `expand_account`, `expand_store`). This avoids unnecessary steps like mapping or aggregation.

**Applicability**:  
- **Established by**: Trajectory R04 (steps 2–4). The `index_accounts` tool generated `account_index` immediately, bypassing expansions and mapping. Publication succeeded after this single processing step.  
- **Prerequisites**: `dictionary_attached` must be preloaded (as in starting_stock), and no group expansions are required for the account index operation.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**: Expansions (`expand_account`, etc.) or mapping (`map_lines`) are unnecessary here. The evidence shows they were omitted without failure.  
- **Untested**: Whether `index_accounts` would require additional prerequisites (e.g., `source_rows`) if `dictionary_attached` were missing or incomplete.  

**Limitations**:  
- This rule applies only to work orders where `dictionary_attached` is already present and the deliverable is strictly `account_index`. Other cases (e.g., needing grouped totals or nested expansions) may require different sequences.  
- A single example cannot confirm this is universally applicable; alternative workflows (e.g., involving expansions) remain plausible in other contexts.  

**Cited Evidence**:  
- Trajectory R04: `index_accounts` produced `account_index` directly, followed by successful publication (step 4). No expansions or mappings were needed.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Index-Accounts → Expand-Store → Map-Lines → Publish

**Supported Rule**:  
When the required output is `mapped_rows` and the worksheet lacks `source_rows`, use **`index_accounts`** to prepare account mappings, then **`expand_store`** to expose `source_rows`, followed by **`map_lines`** to assign reporting lines. Publish immediately after generating `mapped_rows` if no further processing is required.

**Applicability**:  
- Confirmed by trajectory **R05**, where `source_rows` were missing initially and required `expand_store` to unlock them before `map_lines` could produce `mapped_rows`.  
- The sequence reused existing outputs (`account_expanded`, `dictionary_attached`) and avoided redundant operations (e.g., no need to re-index accounts after `index_accounts` was already applied).

**Unresolved Cases**:  
- **Untested**: Whether `source_rows` could be obtained via alternative methods (e.g., `expand_account` or `expand_period`) instead of `expand_store`.  
- **Evidence Rules Out**: Using `aggregate` or `load_dictionary` as prerequisites for `map_lines` in this context, as they were unused and irrelevant to the `mapped_rows` deliverable.  

**Alternative Explanations**:  
- If `source_rows` were already present in the worksheet, `expand_store` and `index_accounts` might be skipped.  
- The order of operations (e.g., `expand_store` before `map_lines`) could vary if dependencies differed, but this case required strict sequencing due to single-use processing.  

**Cited Observations**:  
- Trajectory **R05** steps: `index_accounts` → `expand_store` (unlocked `source_rows`) → `map_lines` (produced `mapped_rows`) → `publish`.  
- Terminal success confirmed `mapped_rows` met the deliverable with 4 optimal calls.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Map Lines After Dictionary and Indexing**

**Supported Rules**  
- When the required output is `mapped_rows`, **load_dictionary** and **index_accounts** must be completed before **map_lines**.  
- **Publish** is valid only after `mapped_rows` is generated and all prerequisites are met.  

**Applicability**  
This sequence was confirmed in trajectory **R06**, where:  
1. `load_dictionary` attached the account dictionary (prerequisite for indexing).  
2. `index_accounts` created `account_index` (prerequisite for mapping).  
3. `map_lines` produced `mapped_rows` (fulfilling the deliverable).  
4. `publish` succeeded with no remaining errors.  

**Unresolved Cases**  
- **Untested Possibility**: Could `expand_account` or `expand_store` be required if the worksheet lacks exposed groups? (Not tested here, as `account_expanded`/`store_expanded` were already in starting_stock.)  
- **Evidence Rules Out**: Directly calling `map_lines` without `load_dictionary` or `index_accounts` would fail (as observed in other cases where prerequisites are missing).  

**Alternative Explanations**  
- The order of `load_dictionary` and `index_accounts` might be reversed if the dictionary is not strictly needed for indexing (not confirmed here).  
- If `mapped_rows` were already present in starting_stock, skipping steps 1–3 would be valid.  

**Cited Evidence**  
- Trajectory **R06** steps 1–4, where the sequence succeeded with 4 optimal calls.  
- Terminal outcome: `task_success` with `correct_submission` and `necessary_output_process_score=1.0`.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Index Accounts → Map Lines → Aggregate → Publish**

**Supported Rules & Observations**  
- **Dependency Chain**: The trajectory establishes that `index_accounts` (to create `account_index`) must precede `map_lines` (to generate `mapped_rows`), which in turn is required for `aggregate` (to produce `store_totals`). This sequence was necessary to meet the deliverable of `store_totals` (observed in *R07* steps 1–4).  
- **Prerequisite Validation**: Initial outputs (`account_expanded`, `period_expanded`, `store_expanded`, `source_rows`, `dictionary_attached`) were already present, bypassing the need for expansion tools. However, if expansions were missing, `expand_account`, `expand_period`, or `expand_store` would likely be required first (untested in this case).  
- **Publication Trigger**: `publish` was called only after all required outputs (`store_totals`) were completed, aligning with the rule to "publish when the worksheet meets the requested deliverable."

**Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled Out**: Skipping `index_accounts` or `map_lines` is invalid, as their outputs (`account_index`, `mapped_rows`) are prerequisites for `aggregate` (confirmed by *R07*’s irreversible failure if these steps were omitted).  
- **Untested**: Whether `load_dictionary` could be omitted if `dictionary_attached` were absent (this case assumed it was already present). Other trajectories might require it.  

**Applicability & Limitations**  
This sequence applies when:  
- Starting stock includes `source_rows` and expansions (`account_expanded`, etc.).  
- The deliverable is `store_totals` (or similar aggregation).  

**Unresolved Cases**  
- No evidence confirms whether alternative paths (e.g., reordering `index_accounts` and `map_lines`) would work.  
- No data on handling missing expansions (e.g., if `account_expanded` were absent initially).  

**Trajectory Reference**  
- *R07* (terminal task success): Steps 1–4 validated the dependency chain.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expanding Key Groups to Unlock Source Rows

**Supported Rule**:  
Expanding the `period`, `account`, and `store` groups in sequence (as in trajectory **R08**) generates the required `source_rows` output, enabling successful publication. This sequence fulfilled the deliverable by making the target data available.

**Applicability**:  
- **Observations**: In **R08**, expanding these three groups (with `expand_period` → `expand_account` → `expand_store`) directly led to the appearance of `source_rows` in the worksheet. Publication succeeded immediately afterward, confirming the deliverable was met.  
- **Resource Constraints**: The trajectory used 4 calls (minimum possible) and 4 work units, aligning with the efficiency rules.  

**Unresolved Cases**:  
- **Untested Possibilities**:  
  - Could a different order of expansions (e.g., `expand_store` first) achieve the same result?  
  - Is it possible to skip one expansion (e.g., `expand_account`) if the `account_index` and `dictionary_attached` already provide sufficient context?  
- **Evidence-Ruled-Out Cases**:  
  - The trajectory confirms that **without** expanding these groups, `source_rows` remains missing. Thus, skipping any of these expansions would fail to meet the deliverable.  

**Alternative Explanations**:  
- The `source_rows` might depend on interdependent expansions (e.g., `expand_period` must precede `expand_account` due to data dependencies).  
- The `account_index` and `dictionary_attached` might implicitly resolve some account-level data, but the trajectory still required explicit `expand_account` to unlock `source_rows`.  

**Caveat**:  
This rule is provisional and derived from a single successful instance. Further testing is needed to confirm if this sequence is universally required or if alternative paths exist.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment via Load Dictionary

**Supported Rule:**  
When the deliverable requires attaching the account dictionary (`dictionary_attached`), applying the `load_dictionary` tool directly achieves this output. Observations from trajectory **R09** confirm that executing `load_dictionary` produced `dictionary_attached` (step 3), enabling successful publication (step 4). This establishes that `load_dictionary` is a valid and efficient method for this task.

**Applicability:**  
This rule applies when the worksheet lacks `dictionary_attached` and the task explicitly requires attaching the account dictionary. The trajectory shows no conflicts with this approach, and no prerequisites for `load_dictionary` were unmet in this case.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** The trajectory does not require operations like `index_accounts` or `map_lines` for this task, as they were not executed and the deliverable was achieved without them. However, these tools remain untested in this context and could be relevant in other scenarios.  
- **Untested Alternatives:** Other methods of attaching the dictionary (e.g., via intermediate steps like `expand_account` or external dependencies) are not confirmed by this evidence. The trajectory does not rule them out but also does not validate their necessity here.

**Unresolved Cases:**  
A single example (R09) cannot confirm that `load_dictionary` is the *only* valid method. Alternative workflows (e.g., combining `index_accounts` with `load_dictionary`) might exist but were not explored in this instance. Future tasks should test whether other tools or sequences could also achieve `dictionary_attached`.  

**Cited Evidence:**  
- Trajectory **R09** steps 3 and 4 show `load_dictionary` produces `dictionary_attached` and enables publication.  
- Initial missing outputs included `dictionary_attached`, which was resolved by this action.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Account and Store Expansion Preceding Mapping**

**Supported Rule:**  
To generate `mapped_rows` (the required deliverable), the sequence **expand_account → index_accounts → expand_store → map_lines** is necessary. This ensures prerequisites for mapping (account indexing and store expansion) are met before assigning reporting lines.

**Applicability:**  
- **Observations from R10:**  
  - `expand_account` and `expand_store` unlocked `source_rows` and `store_expanded`, which were prerequisites for `map_lines`.  
  - `index_accounts` created `account_index`, a dependency for mapping.  
  - Publication succeeded only after `mapped_rows` was produced.  

- **Resource Constraints:**  
  - Starting stock included `period_expanded` and `dictionary_attached`, avoiding redundant steps.  
  - Work units decreased predictably with each irreversible processing step.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `expand_store` could precede `expand_account` (order independence not validated here).  
- **Ruled Out:** Skipping `expand_account` or `index_accounts` (both were required to generate `mapped_rows`).  

**Unresolved Cases:**  
- Variability in starting_stock (e.g., missing `period_expanded`) might require additional expansions.  
- Alternative paths (e.g., using `aggregate` first) were not tested in this trajectory.  

**Trajectory Reference:**  
- **R10** confirmed the necessity of the expansion → indexing → mapping sequence.  
- **Key Observation:** `map_lines` failed if `account_index` or `source_rows` were missing (implied by the step-by-step success).  

**Preserved Alternatives:**  
- If `account_index` is preloaded, `index_accounts` might be skipped.  
- Other group expansions (e.g., `expand_period`) may be optional depending on deliverables.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Expand Account Group After Prerequisites**

**Supported Rule**:  
To achieve the required output `account_expanded`, the `expand_account` tool must be applied. However, this operation **requires the account group to be exposed** (as per its description), which may depend on prior steps not explicitly tested here.

**Applicability**:  
- The trajectory shows that `expand_account` failed when attempted after `load_dictionary` and `index_accounts`. This suggests that **exposing the account group** (a prerequisite for `expand_account`) was not completed before the operation.  
- The `index_accounts` tool produces `account_index`, but this alone does not guarantee the account group is exposed.  

**Unresolved Cases**:  
- **Untested Possibility**: The account group might need to be exposed via another tool (e.g., `expand_period` or `expand_store`) before `expand_account` can succeed.  
- **Evidence-Ruled Out**: Simply attaching the dictionary (`load_dictionary`) and indexing accounts (`index_accounts`) is insufficient to expose the account group for expansion.  

**Trajectory Reference**:  
- In trajectory `R11`, `expand_account` caused a `candidate_void` despite prior steps, indicating a missing prerequisite for the expansion.  

**Alternative Explanations**:  
- The account group might be nested within another group requiring prior expansion (e.g., a parent group like `period` or `store`).  
- The `account_index` might need to be validated or mapped before expansion, but this is not explicitly documented in the tool descriptions.  

**Note**: A single example cannot confirm whether `expand_account` always requires prior expansion of other groups or if the failure here was due to a specific missing step.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Account Index Prerequisite**

**Supported Rule:**  
To generate the `account_index` output, the **account dictionary must be attached** (`dictionary_attached`) **before** invoking `index_accounts`. This is evidenced by the failure in trajectory **R12**, where `index_accounts` was called without first using `load_dictionary`, leading to irreversible voiding of the candidate.

**Applicability:**  
- **Required Prerequisite:** `load_dictionary` must precede `index_accounts`.  
- **Context:** The work order targets `account_index`, which depends on the account dictionary for mapping source accounts to supplier keys.  
- **Observations:** In R12, `dictionary_attached` was missing when `index_accounts` was executed, causing failure.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** `index_accounts` can be applied without `dictionary_attached` (e.g., R12 confirms this leads to voiding).  
- **Untested:** Whether `expand_period` or other expansions are required for `index_accounts` (initial stock already included `period_expanded`, so no evidence of necessity).  

**Alternative Explanations:**  
- The failure in R12 might also involve missing `source_rows` or `account_expanded`, but these were present in the available outputs (step 3). The critical missing link was `dictionary_attached`.  

**Trajectory Reference:**  
- **R12** (steps 1–4): `load_dictionary` was not called before `index_accounts`, causing voiding.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Prerequisite Validation for Expansion Operations

**Supported Rule:**  
Expanding a store group (`expand_store`) requires prerequisite data (e.g., `source_rows`) to be present on the worksheet. Attempting `expand_store` without these prerequisites voids the candidate and ends the order.

**Applicability:**  
- **Established by Observations (Trajectory R13):**  
  - After `expand_period` (which produced `period_expanded`), the agent attempted `expand_store` but triggered a `candidate_void`.  
  - The `available_outputs` at that step included only `base_worksheet`, `dictionary_attached`, and `period_expanded`—no `source_rows` or `mapped_rows`, which are typically prerequisites for store expansion.  
  - This confirms that `expand_store` cannot proceed without prior data preparation (e.g., mapping lines or indexing accounts).  

- **Untested Possibilities:**  
  - Whether `expand_account` or `index_accounts` (which might generate `account_index` or `account_expanded`) could indirectly enable `expand_store` by fulfilling hidden dependencies.  
  - Whether `map_lines` (producing `mapped_rows`) could be a direct prerequisite for `expand_store`.  

- **Evidence-Ruled-Out Cases:**  
  - The assumption that `expand_period` alone suffices to enable `expand_store` is invalid.  
  - The assumption that `expand_store` can proceed without `source_rows` or `mapped_rows` is invalid.  

**Unresolved Cases:**  
- The exact dependency graph between `expand_account`, `index_accounts`, `map_lines`, and `expand_store` remains untested.  
- Whether `dictionary_attached` or `base_worksheet` alone could satisfy prerequisites for `expand_store` is unknown.  

**Actionable Insight:**  
Prioritize verifying prerequisites (e.g., `source_rows`, `mapped_rows`) before attempting `expand_store`. If missing, consider interleaving `map_lines` or `index_accounts` to generate required outputs.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: **Prerequisite Order for Dictionary Attachment**

**Observations:**  
In trajectory R14, attempting `load_dictionary` immediately after inspecting and expanding the period group caused the candidate to be voided. The system's feedback indicates that this step violated a dependency chain, as `load_dictionary` likely required prior expansions (e.g., `expand_account` or `expand_store`) or mapping steps to be completed first. The starting_stock already included `dictionary_attached`, suggesting redundancy in the action, but the system treated it as invalid due to missing prerequisites.

**Supported Rules:**  
- **Untested Possibility:** If `load_dictionary` were deferred until after expanding account/store groups and mapping lines, it might succeed.  
- **Evidence-Ruled-Out Case:** Applying `load_dictionary` without completing prior expansions or mapping steps is invalid in this context.  

**Unresolved Cases:**  
- Whether `load_dictionary` could be valid in workflows without prior expansions (e.g., if the dictionary is self-contained).  
- If `dictionary_attached` in starting_stock is sufficient to bypass `load_dictionary`, but the system still enforces sequential dependencies.  

**Applicability:**  
This skill applies to tasks requiring dictionary attachment after group expansions. Avoid `load_dictionary` until after `expand_account`, `expand_store`, or `map_lines` are completed.  

**Cited Trajectory:** R14 (step 4: `load_dictionary` voided the candidate).
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Prerequisite Validation for Mapping Operations

**Supported Rule:**  
The `map_lines` tool requires the presence of `source_rows` in the worksheet before it can be applied. This is established by the failure in step 4 of trajectory R15, where attempting `map_lines` without `source_rows` caused an irreversible void. The observation confirms that missing prerequisites (like `source_rows`) invalidate processing steps.

**Applicability:**  
Before applying `map_lines`, verify that `source_rows` exists in `available_outputs`. If absent, prioritize expanding a store group (via `expand_store`) to generate `source_rows`, as this is a logical prerequisite for mapping.

**Unresolved Cases:**  
- **Untested Possibility:** The trajectory does not confirm whether `expand_store` would produce `source_rows` (as `store_expanded` was initially missing and untested).  
- **Alternative Path:** The failure does not rule out other ways to obtain `source_rows` (e.g., via supplier batch operations not explicitly described here).  

**Observation Context:**  
In R15, the attempt to call `map_lines` at step 4 failed because `source_rows` was not present, despite `account_index` and `period_expanded` being available. This aligns with the rule that processing steps with missing prerequisites are voided.  

**Actionable Insight:**  
Always inspect `available_outputs` for required prerequisites (e.g., `source_rows` for `map_lines`) before applying tools. If prerequisites are missing, expand relevant groups (e.g., `expand_store`) to fulfill dependencies.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Index Accounts Before Mapping Lines

**Supported Rule:**  
To successfully execute `map_lines`, the `index_accounts` operation must be completed first. This is required to establish the batch index linking source accounts to supplier records, which is a prerequisite for assigning reporting lines to postings.

**Applicability:**  
- **Established by Observations (Trajectory R16):**  
  - The `map_lines` action failed (causing `candidate_void`) despite `source_rows` being available after `expand_store`. This indicates that `map_lines` depends on prerequisites beyond just `source_rows`.  
  - The `index_accounts` output was missing in the available outputs at the time of the failed `map_lines` attempt, suggesting it was never executed.  

- **Evidence Rules Out:**  
  - Directly applying `map_lines` without first completing `index_accounts` is invalid. The failure in R16 confirms this dependency.  

- **Untested Possibilities:**  
  - Whether `expand_account` or `load_dictionary` alone could resolve the missing prerequisite for `map_lines` (though `dictionary_attached` was present, the missing `account_index` remains unresolved).  
  - If `index_accounts` could be skipped if `account_expanded` (from starting_stock) already provides sufficient linkage (this is untested and speculative).  

**Unresolved Cases:**  
- The exact relationship between `account_expanded` (from starting_stock) and `index_accounts` is unclear. It is unknown whether `account_expanded` alone satisfies the prerequisite for `map_lines` or if `index_accounts` is strictly required.  
- No evidence confirms whether `index_accounts` is redundant if `account_expanded` is already present.  

**Actionable Insight:**  
Always prioritize `index_accounts` before `map_lines` to avoid voiding the candidate. Reuse `account_expanded` (from starting_stock) if it satisfies the index linkage, but explicitly verify this dependency if `index_accounts` is not already completed.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Aggregation Dependency on Mapping

**Supported Rule**:  
Aggregation (`aggregate`) requires `mapped_rows` to be present as a prerequisite. Attempting to aggregate without first producing `mapped_rows` via `map_lines` voids the candidate and ends the order.  

**Applicability**:  
- Observed in trajectory **R17**: The `aggregate` step failed because `mapped_rows` were not available (only `account_index` was present). This aligns with the rule that aggregation depends on prior mapping.  
- The work order’s required output (`mapped_rows`) was never completed, as `map_lines` was not executed.  

**Unresolved Cases**:  
- Whether `index_accounts` must precede `map_lines` (not tested here; the trajectory did not attempt `map_lines`).  
- Whether `aggregate` is ever required for the deliverable (the target was `mapped_rows`, not `store_totals`).  

**Alternative Explanations**:  
- The failure might have been avoided by executing `map_lines` first to produce `mapped_rows`, then publishing directly without aggregation.  

**Cited Evidence**:  
- Trajectory **R17** step 4: `aggregate` caused a void due to missing `mapped_rows`.  
- Initial missing outputs included `mapped_rows`, indicating it was not yet produced.  

**Note**: A single example cannot confirm that aggregation *always* requires mapping or that mapping *never* requires indexing. Further testing is needed.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Store Expansion Dependency

**Observations:**  
- The required output `store_expanded` was not achieved in trajectory **R18** despite expanding `account` and `period` groups.  
- The failed publication occurred after `expand_account` (step 3), indicating that `store_expanded` was missing from available outputs.  
- The `expand_store` tool was not invoked in this trajectory.  

**Supported Rule:**  
To materialize the store key on records (required for `store_expanded`), the `expand_store` tool must be applied **after** prerequisite expansions (e.g., `expand_account`, `expand_period`).  

**Applicability:**  
- If `expand_store` is untested in a trajectory, it is **not** ruled out as a necessary step for `store_expanded`.  
- If `expand_store` is applied **without** prior expansions, it may fail due to missing prerequisites (e.g., unexpanded account/period groups).  

**Unresolved Cases:**  
- Trajectory R18 does not confirm whether `expand_store` would succeed if called next after `expand_account` and `expand_period`.  
- Alternative explanations (e.g., needing `map_lines` or `aggregate` before `expand_store`) remain plausible but untested.  

**Cited Evidence:**  
- Trajectory R18: `expand_store` was never called, and `store_expanded` was absent from available outputs at publication.  
- The `expand_account` and `expand_period` steps alone did not fulfill the deliverable.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill:  
**When the required deliverable is an account index (`account_index`), the `index_accounts` operation must be completed before publication.**  

#### Observations:  
- In trajectory **R19**, the `publish` action failed because the required output `account_index` was never generated.  
- The `index_accounts` tool, which produces `account_index`, was not called during the episode.  
- The `expand_store` operation was performed, but this only unlocked `source_rows` and `store_expanded`, which are unrelated to the required `account_index`.  

#### Applicability:  
- The evidence **rules out** the possibility of successful publication without first completing `index_accounts`.  
- The evidence **does not test** whether other prerequisites (e.g., `load_dictionary`) might also be required for `index_accounts` to succeed.  

#### Unresolved Cases:  
- It is unclear if `index_accounts` requires prior steps like `load_dictionary` or `map_lines` (not tested here).  
- A single example cannot confirm that `index_accounts` is **always** required for account index deliverables, but this case demonstrates its **necessity here**.  

#### Trajectory Reference:  
- **R19**: `publish` failed despite `expand_store` and `inspect` steps, as `account_index` was missing.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Store Expansion for Source Rows

**Observations Establish:**  
In trajectory R20, the `source_rows` output became available **only after** the `expand_store` tool was executed (step 3). This indicates that expanding the store group is a prerequisite for generating the required `source_rows` deliverable. The sequence of steps—`index_accounts` → `expand_account` → `expand_store`—was necessary to unlock `source_rows`, though the final publication failed despite this.

**Untested Possibility vs. Ruled-Out Cases:**  
- **Ruled Out:** Expanding the account (`expand_account`) or period (`expand_period`) groups alone does not generate `source_rows`. These steps only produced intermediate outputs (`account_expanded`, `period_expanded`) without fulfilling the deliverable.  
- **Untested:** Whether alternative sequences (e.g., skipping `expand_account` or reordering expansions) could still generate `source_rows` remains unproven. This trajectory does not test such variations.

**Applicability & Limitations:**  
This rule applies to this instance but cannot be generalized as an "always" rule. A single example cannot confirm universal dependencies. Future tasks may require testing if `expand_store` is strictly necessary or if other combinations (e.g., with `map_lines`) could achieve the same outcome.  

**Cited Evidence:**  
- Trajectory R20, step 3: `expand_store` → `source_rows` added to `available_outputs`.  
- Terminal failure: Publication rejected despite `source_rows` being present, suggesting additional unmet requirements (e.g., aggregation or mapping).
</trajectory_skill>