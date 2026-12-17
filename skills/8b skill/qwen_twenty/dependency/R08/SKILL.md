<trajectory_skill id="R01">


### Provisional Skill: Period Expansion for Target Output  
**Supported Rule**: If the required output is `period_expanded`, then the operation `expand_period` must be applied to materialize the period key.  
**Applicability**: Valid when the target explicitly requires `period_expanded` and no other grouping expansions (e.g., `store_expanded`, `account_expanded`) are needed.  
**Observations**:  
- Trajectory **R01** confirms that applying `expand_period` directly produces the required `period_expanded` output, fulfilling the work order's goal.  
- The successful publication after step 2 (without additional expansions) rules out the necessity of other tools like `expand_store` or `expand_account` in this specific case.  
**Unresolved Cases**:  
- Untested possibilities: If multiple grouping keys (e.g., period and store) were required, would `expand_period` alone suffice, or would additional expansions be needed?  
- Alternative explanations: The absence of other expansions might reflect the specific configuration of the base worksheet (e.g., pre-existing store or account data).  

**Caveat**: This rule is derived from a single example and cannot generalize to all scenarios. Other workflows may require additional steps.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Account Expansion for Required Output**

**Supported Rule:**  
If the required output is `account_expanded`, perform the `expand_account` tool **after** an initial `inspect` step. Publishing can proceed once `account_expanded` is available, regardless of other expansions (e.g., `period_expanded`) performed earlier.  

**Applicability:**  
This rule applies when the target deliverable explicitly requires `account_expanded` and the starting_stock includes `account_index` (as in the example). It assumes the worksheet already contains the supplier's batch and `base_worksheet`.  

**Unresolved Cases:**  
- **Order of Expansions:** The trajectory shows `expand_period` was performed before `expand_account`, but the required output was achieved. This suggests that other expansions (e.g., `period_expanded`) may be optional or context-dependent, though their necessity is not ruled out for other workflows.  
- **Missing Prerequisites:** If `account_index` is absent from starting_stock, `expand_account` would fail (as it relies on it). However, the example assumes `account_index` is preloaded.  

**Observations from Trajectory R02:**  
- `inspect` confirmed available outputs (`account_index`, `base_worksheet`).  
- `expand_account` produced `account_expanded`, satisfying the required output.  
- `publish` succeeded after `account_expanded` was generated, validating the rule.  

**Alternative Explanations:**  
- The `expand_period` step might have been a redundant or context-specific action (e.g., to meet broader reporting requirements).  
- The absence of `map_lines` or `load_dictionary` suggests the deliverable did not require mapping or dictionary attachment, which could vary per task.  

**Caveat:**  
This rule is **not generalizable** to all cases. For example, if `account_expanded` depends on additional prerequisites (e.g., `dictionary_attached`), the rule would fail. Always verify available_outputs before applying `expand_account`.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill:  
**"Expanding the store group directly produces the required 'store_expanded' output, enabling publication without needing additional expansions."**  

### Observations:  
- **Tested Possibility**: The trajectory confirms that expanding the store group (step 3) adds `store_expanded` to available outputs, which satisfies the work order's target. Publishing immediately after this step (step 4) is accepted, indicating that `store_expanded` alone meets the deliverable requirement.  
- **Evidence Rules Out**: Expanding other groups (e.g., account or period) is unnecessary for this specific task. The trajectory includes these steps, but their inclusion does not affect the success of the deliverable, suggesting they are optional or unrelated to the required output.  
- **Unresolved Cases**: If other outputs (e.g., `account_expanded`, `period_expanded`) were required, additional expansions might be needed. However, this instance only necessitates `store_expanded`, so the skill applies specifically to that scenario.  

### Applicability:  
This rule applies when the deliverable explicitly requires `store_expanded` and no other grouping expansions are needed. It does not generalize to cases requiring multiple expansions (e.g., for aggregated totals or cross-group analysis).  

### Citation:  
Trajectory **R03** demonstrates that expanding the store group directly achieves the required output, with publication succeeding on the fourth step. The evidence rules out the necessity of expanding other groups for this deliverable.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: Dictionary Attachment and Publication  
**Supported Rule**: When the required output is `dictionary_attached` and the starting_stock includes `base_worksheet` and `account_index`, the correct action is to call `load_dictionary` immediately, followed by `publish` to complete the task. This sequence avoids unnecessary steps (e.g., expansions or mappings) that are not prerequisites for the deliverable.  

**Applicability**: Valid for work orders requiring only the attachment of an account dictionary, where the base worksheet and account index are already available.  

**Unresolved Cases**:  
- **Untested Possibility**: If additional grouping expansions (e.g., `expand_account`, `expand_period`) were required in other scenarios, they might be necessary for downstream steps. However, this trajectory demonstrates that such expansions are not needed for the `dictionary_attached` deliverable.  
- **Alternative Explanation**: The `inspect` step before `load_dictionary` ensures no prior operations void the candidate, but this is a general safeguard rather than a specific dependency.  

**Evidence**:  
- **Trajectory R04** confirms that `load_dictionary` produces the required output without prerequisites (no irreversibility or failure).  
- **Publication Success**: The terminal state shows the deliverable was accepted with minimal calls (2 steps), validating the efficiency of this approach.  

**Limitation**: This rule applies only to the specific conditions in this instance. Other work orders with different deliverables (e.g., requiring aggregations or mappings) may necessitate additional steps.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill:  
**Rule**: To fulfill a reporting-line detail request requiring `mapped_rows`, load the dictionary (`load_dictionary`), expand the store (`expand_store`), map lines (`map_lines`), and publish (`publish`) in sequence. This sequence ensures prerequisite outputs (`dictionary_attached`, `store_expanded`) are available for mapping and final submission.  

**Applicability**:  
- **Supported by**: Trajectory R05 (ID: R05) demonstrates that `load_dictionary` (step 1) and `expand_store` (step 2) are prerequisites for `map_lines` (step 3), which generates `mapped_rows` (required output). Publication follows successfully.  
- **Rules out**: Skipping `expand_store` or `load_dictionary` would leave missing prerequisites (e.g., `store_expanded` or `dictionary_attached`), invalidating `map_lines` and preventing `mapped_rows`.  

**Unresolved Cases**:  
- Alternative sequences (e.g., expanding accounts/periods first) might also work, but this trajectory does not test them.  
- The example does not confirm if `expand_account`/`expand_period` are always required, as they were not used here.  

**Caveat**: This sequence is optimal for the given case but does not establish universal rules. Other valid paths may exist depending on starting stock and deliverable requirements.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rules**:  
1. **Dependency Order**: `index_accounts` → `load_dictionary` → `map_lines` → `publish` is required to produce `mapped_rows` for the deliverable.  
2. **Prerequisite Validation**: `account_index` and `dictionary_attached` must be generated before `map_lines` can assign reporting lines.  
3. **Final Step**: `publish` is valid only when `mapped_rows` is available and no prior steps void the candidate.  

**Observations**:  
- Trajectory R06 (synthetic) confirms that executing these steps in order achieves the target output (`mapped_rows`) with optimal efficiency (4 calls).  
- The sequence avoids voiding the candidate by ensuring no redundant operations (e.g., reapplying `index_accounts` after `map_lines`).  

**Untested Possibilities**:  
- Could alternative tools like `expand_*` groups interfere if not properly ordered?  
- Might `aggregate` or `inspect` be used to reduce calls in other contexts?  

**Evidence Rules Out**:  
- Using `map_lines` before `index_accounts` or `load_dictionary` would fail due to missing prerequisites.  
- Skipping `load_dictionary` would prevent dictionary attachment, invalidating `map_lines`.  

**Unresolved Cases**:  
- The trajectory does not test scenarios with missing `starting_stock` elements (e.g., `source_rows` absence).  
- No evidence addresses whether `expand_*` operations are mandatory for all work orders.  

**Applicability**: Valid for work orders requiring `mapped_rows` as the deliverable, provided `source_rows` and supplier batch are preloaded.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **"Aggregate store totals after mapping and dictionary loading"**

**Supported Rules:**  
1. **Prerequisite Order:**  
   - `load_dictionary` must precede `map_lines`, which must precede `aggregate` to produce `store_totals`.  
   - `store_totals` requires `mapped_rows` (from `map_lines`) and `dictionary_attached` (from `load_dictionary`).  

2. **Publication Trigger:**  
   - `publish` can be executed **only after** `store_totals` is generated, as confirmed by the terminal success in trajectory R07.  

**Applicability:**  
- Valid for work orders requiring `store_totals` as the deliverable, provided the starting stock includes `source_rows`, `account_expanded`, `period_expanded`, and `store_expanded`.  
- Assumes no missing prerequisites (e.g., `dictionary_attached` must already be available or generated via `load_dictionary`).  

**Unresolved Cases:**  
- **Alternative Paths:** If `mapped_rows` is already present (e.g., from prior steps), `map_lines` may be skipped, but this was not tested in the trajectory.  
- **Tool Reordering:** The sequence `load_dictionary → map_lines → aggregate` is optimal here, but other valid orders (e.g., `expand_*` tools first) might exist for different grouping requirements.  

**Evidence Rules Out:**  
- Using `aggregate` before `map_lines` would fail (missing `mapped_rows`).  
- Publishing without `store_totals` would result in a failed submission (as seen in failed episodes).  

**Caveat:**  
This skill is derived from trajectory R07 and assumes the presence of starting stock outputs. It does not generalize to cases where prerequisites are missing or deliverables differ.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Group Expansion for Source Rows Availability

**Supported Rule**:  
When the required deliverable is `source_rows` and the starting_stock includes `account_index` and `dictionary_attached`, expanding the outermost groups (`expand_account`, `expand_period`, `expand_store`) in sequence will make `source_rows` available for publication. This approach achieves the target in 4 calls, avoiding unnecessary steps like `map_lines` or `aggregate`.

**Applicability**:  
This rule applies specifically to work orders where:  
1. `source_rows` is the required output.  
2. `account_index` and `dictionary_attached` are already present in starting_stock.  
3. The deliverable does not require mapping or aggregation (e.g., `source_rows` is directly accessible via group expansion).  

**Unresolved Cases**:  
- **Alternative Paths**: If `source_rows` is not available after group expansion (e.g., in a different trajectory), additional steps like `map_lines` or `load_dictionary` may be required.  
- **Group Dependencies**: The order of expansion (e.g., `expand_period` before `expand_account`) may vary based on nested group structures, which are not universally predictable.  

**Evidence**:  
- Trajectory **R08** demonstrates that expanding `account`, `period`, and `store` groups sequentially (steps 1–3) results in `source_rows` becoming available (step 3), enabling successful publication (step 4).  
- The terminal outcome confirms this path is optimal (`minimum_total_calls` = 4, `success_and_optimal` = true).  

**Caveat**:  
This rule is provisional and instance-specific. It does not establish an "always" rule, as other configurations (e.g., missing `account_index` or requiring mapping) would necessitate different processing steps.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: **Account Index Generation via Store Expansion**

**Supported Rules:**  
1. **Prerequisite Expansion:** To produce `account_index`, the `expand_store` tool must be applied first to generate `source_rows`. This is inferred from the trajectory where `source_rows` became available after `expand_store` (Step 2), enabling subsequent `index_accounts` (Step 3).  
2. **Direct Mapping:** Once `source_rows` is available, `index_accounts` directly produces `account_index` (Step 3), fulfilling the work order's target.  
3. **Publication Timing:** `publish` should be called immediately after `index_accounts` completes, as demonstrated in Step 4, where publication was accepted without requiring intermediate aggregation or mapping steps.  

**Applicability:**  
This rule applies when the starting_stock includes `account_expanded` and `period_expanded` (as in this instance), and the required output is `account_index`. It assumes `source_rows` is a hidden prerequisite for `index_accounts`, which is not explicitly stated in the tool descriptions but is inferred from the trajectory.  

**Unresolved Cases:**  
- **Alternative Prerequisites:** Could `expand_account` or `expand_period` be required in other scenarios? The evidence rules this out here, as those expansions were already present in `starting_stock`.  
- **Order Flexibility:** Could `index_accounts` be applied before `expand_store`? The trajectory’s success rules this out, as `source_rows` was not available prior to Step 2.  
- **Tool Redundancy:** Could `map_lines` or `aggregate` be used instead of `index_accounts`? The trajectory’s publication of `account_index` directly contradicts this, indicating `index_accounts` is the sole valid path.  

**Citation:**  
Trajectory ID: `R09` (synthetic). Observations confirm `source_rows` dependency and the direct mapping of `index_accounts` to `account_index`. The terminal outcome (`task_success`: `true`) validates the efficacy of this sequence.  

**Note:** This skill is provisional and cannot generalize to cases where `source_rows` is absent or where additional expansions (e.g., `account`, `period`) are required.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**When the target output is `mapped_rows`, ensure `source_rows` are available by expanding the store (`expand_store`) before applying `map_lines`.**  

### Observations:  
- **Dependency Established**: The trajectory (R10) shows `source_rows` becomes available **only after** `expand_store` is executed. This directly enables `map_lines` to produce `mapped_rows`.  
- **Evidence Rules Out**: Other expansions (e.g., `expand_account`, `expand_period`) do not generate `source_rows`. The initial `starting_stock` lacks `source_rows`, confirming it is not pre-supplied.  
- **Unresolved Cases**: The necessity of `load_dictionary` or `index_accounts` for `map_lines` remains untested here, as the trajectory prioritizes store expansion for `source_rows`.  

### Applicability:  
This rule applies when `source_rows` are absent from `starting_stock` and `mapped_rows` is the required output. It assumes `expand_store` is the sole pathway to `source_rows` in this context.  

### Alternative Explanations:  
- If `source_rows` were pre-existing in `starting_stock`, this rule would not apply.  
- Other tools (e.g., `index_accounts`) might indirectly influence `map_lines`, but the trajectory does not confirm this.  

### Citation:  
Trajectory **R10** demonstrates that `expand_store` generates `source_rows`, enabling `map_lines` to complete the workflow.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Account Expansion Requires Precedent Indexing and Dictionary Attachment**

**Supported Rules:**  
1. **Expand Account Dependency**: The `expand_account` tool requires the presence of `account_index` and `dictionary_attached` before execution.  
   - *Applicability*: Valid in cases where `account_expanded` is a target output (e.g., "Hand off the worksheet with original source account codes").  
   - *Evidence*: Trajectory R11 attempted `expand_account` after `index_accounts` (produces `account_index`) and `load_dictionary` (produces `dictionary_attached`), but the operation failed with a "candidate_void" status.  

2. **Irreversible Failure Handling**: If `expand_account` fails, the entire workflow is voided, necessitating reevaluation of prerequisites or tool order.  
   - *Applicability*: Critical for workflows dependent on group expansions (e.g., `account_expanded`, `period_expanded`).  
   - *Evidence*: Trajectory R11’s failure at step 4 terminated the order, confirming that irreversible failures in `expand_account` halt progress.  

**Unresolved Cases:**  
- **Untested Possibility**: Could `expand_account` require additional outputs (e.g., `base_worksheet` or `source_rows`) not explicitly listed in its prerequisites?  
- **Ruled Out**: The failure was not due to missing `base_worksheet` (already present) or incorrect tool order (as `index_accounts` and `load_dictionary` were completed prior).  

**Alternative Explanations:**  
- The failure might stem from a tool-specific constraint (e.g., `expand_account` cannot run if `account_index` is incomplete).  
- A missing prerequisite (e.g., a specific flag or metadata) could have invalidated the operation.  

**Caveat:** This skill is provisional; a single failure does not confirm an "always" rule. Further testing with varying prerequisites is required.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Load Dictionary Prerequisite Dependency**

**Supported Rule:**  
The `load_dictionary` tool must be preceded by the `index_accounts` operation to ensure the batch index is built, as attempting to load the dictionary without this step voids the candidate.  

**Applicability:**  
This rule applies when the target output is `dictionary_attached`, and the `load_dictionary` tool is used in a trajectory where `index_accounts` has not been executed prior.  

**Unresolved Cases:**  
- The exact prerequisites for `load_dictionary` are not explicitly defined in the tool descriptions, leaving alternative dependencies (e.g., `source_rows`, `mapped_rows`, or `store_expanded`) as possible untested factors.  
- The failure in trajectory R12 could also stem from missing outputs (e.g., `account_index` not being available) or conflicting operations, which are not conclusively ruled out by the evidence.  

**Observations:**  
- Trajectory R12 failed at `load_dictionary` (step 4), with the candidate voided, suggesting a prerequisite was unmet.  
- Prior steps only included `expand_account`, `expand_store`, and `inspect`, omitting `index_accounts`, which is required to build the batch index (a logical prerequisite for dictionary attachment).  

**Caveats:**  
- This rule is inferred from the failure in R12 and cannot establish a universal "always" rule.  
- Other trajectories may require different prerequisites, and further testing is needed to confirm dependencies.  

**Cited Evidence:**  
- Trajectory ID: R12  
- Terminal outcome: `task_success`: `false`, `candidate_voided`: `true` (step 4).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Store Expansion Prerequisites  
**Supported Rule**: Expanding the store group (`expand_store`) requires that all outermost groups (e.g., `period_expanded`, `account_expanded`, or `account_index`) are first processed, and the operation cannot be reapplied if already performed by the supplier or during this order.  

**Applicability**:  
- **Established by Observations**: The trajectory shows that attempting `expand_store` after `expand_period` (but not `expand_account` or `index_accounts`) resulted in a `candidate_void` failure. This rules out the possibility of performing `expand_store` independently of other expansions.  
- **Untested Possibility**: The exact prerequisites for `expand_store` (e.g., whether `account_expanded` or `account_index` must be active) remain unresolved. The failure could stem from missing dependencies (e.g., unexpanded accounts) or redundant operations.  

**Alternative Explanations**:  
1. **Supplier Overlap**: The supplier may have already performed `expand_store`, making reapplication invalid.  
2. **Missing Dependencies**: `expand_store` might require `account_expanded` or `period_expanded` to be active in a specific order.  
3. **Group State Conflict**: The store group might be locked or require a different expansion sequence (e.g., `expand_account` before `expand_store`).  

**Caveats**:  
- A single failure does not confirm a "never" rule; `expand_store` could succeed under different conditions (e.g., with additional prerequisites).  
- The trajectory’s `store_expanded` output was never achieved, so success conditions remain unverified.  

**Cited Evidence**: Trajectory R13 (step 4) shows `expand_store` caused a `candidate_void` failure, confirming that reapplication or missing prerequisites invalidate the operation.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill:  
**Order of Operations for Indexing Accounts**  
- **Supported Rule**: `index_accounts` must be preceded by `load_dictionary` and `expand_account` to avoid voiding the candidate.  
- **Applicability**: This rule applies when `index_accounts` fails due to missing prerequisites, as observed in trajectory R14.  
- **Unresolved Case**: The failure in R14 could also stem from untested dependencies (e.g., missing period expansion or store expansion).  
- **Evidence**: Trajectory R14's `index_accounts` step voided the candidate, ruling out its use without `load_dictionary` and `expand_account`.  
- **Alternative Explanation**: The `account_index` might have been incomplete or incompatible with the supplier's batch, though this is not confirmed.  

**Citation**: Trajectory R14 (step 4) demonstrates that `index_accounts` cannot be applied without prior `load_dictionary` and `expand_account`, as its execution voided the candidate. This rules out the possibility of using `index_accounts` independently in similar contexts.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Dependency on `source_rows` for `map_lines`

**Supported Rule:**  
The `map_lines` tool requires the presence of `source_rows` as a prerequisite. Without it, the operation fails with an irreversible candidate void.  

**Applicability:**  
This rule applies when `map_lines` is attempted in a context where `source_rows` is not already available in the worksheet. It is critical for workflows requiring mapping of original postings to reporting lines.  

**Observations from Trajectory R15:**  
- The step `map_lines` failed with a `candidate_void` error, confirming that `source_rows` was absent.  
- The starting_stock and available outputs after `load_dictionary` did not include `source_rows`, indicating it was not generated by any prior tool.  
- The failure rules out the possibility of using `map_lines` without explicitly ensuring `source_rows` is present.  

**Unresolved Cases:**  
- **Untested Possibility:** If `source_rows` were generated by an unlisted tool or derived from `base_worksheet` (not explicitly defined in the toolset), `map_lines` might succeed. However, the current toolset does not include such a step.  
- **Alternative Explanation:** The absence of `source_rows` could stem from a missing prerequisite in the workflow (e.g., a tool to generate it from `base_worksheet`), which is not addressed in the provided toolset.  

**Conclusion:**  
The trajectory demonstrates that `map_lines` cannot be applied without `source_rows`, which is not part of the starting_stock or produced by any listed tool. This failure underscores the necessity of verifying prerequisites before invoking dependent operations.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Precedence of `load_dictionary` Before `map_lines`**

**Supported Rule:**  
If the deliverable requires `mapped_rows` (e.g., for reporting line assignment), the `load_dictionary` tool must be executed before `map_lines` to ensure the account dictionary is attached. This is inferred from the failure of `map_lines` in the trajectory, which likely lacked the prerequisite `dictionary_attached`.

**Applicability:**  
This rule applies when `map_lines` is used to assign reporting lines, as the dictionary is critical for mapping accounts to reporting lines. It is necessary to attach the dictionary via `load_dictionary` before processing begins.

**Unresolved Cases:**  
The failure of `map_lines` in the trajectory could have alternative causes (e.g., missing `source_rows` or `account_index`). However, the evidence rules out other dependencies being met, as `account_index` and `source_rows` were available. Thus, the untested possibility is that the dictionary attachment was the missing prerequisite.

**Observations:**  
- Trajectory **R16** failed at `map_lines` with `candidate_voided: true`, indicating an irreversible failure.  
- `dictionary_attached` was not in the initial `starting_stock` or executed steps, suggesting it was unmet.  
- `load_dictionary` was omitted from the tool order, leading to the failure.  

**Alternative Explanations:**  
While the dictionary absence is the most plausible cause, other untested factors (e.g., incomplete data in `source_rows`) could also explain the failure. However, the evidence strongly implicates the missing dictionary as the critical missing prerequisite.  

**Conclusion:**  
The trajectory demonstrates that `load_dictionary` must precede `map_lines` for successful execution. This rule is provisional but supported by the observed failure in R16.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Dictionary Attachment and Mapping Lines for Reporting-Line Assignment**

**Supported Rules:**  
1. **Load the dictionary** (`load_dictionary`) is a prerequisite for mapping operations, as it attaches the account dictionary to the workbook.  
2. **Map lines** (`map_lines`) must be executed **before** attempting aggregation (`aggregate`) to produce the required output `mapped_rows`.  
3. **Aggregate** is irrelevant for the deliverable `mapped_rows` and should not be used prematurely, as it requires `mapped_rows` as an input (which is not available until `map_lines` is completed).  

**Applicability:**  
- This skill applies to work orders requiring `mapped_rows` as the deliverable.  
- It assumes the starting stock includes `source_rows`, `account_index`, and `dictionary_attached` (via `load_dictionary`).  

**Unresolved Cases:**  
- The trajectory does not test whether `map_lines` is the only required step or if further operations (e.g., `expand_*` tools) are needed.  
- The failure of `aggregate` in the trajectory does not definitively rule out its use in other contexts (e.g., if `mapped_rows` were a prerequisite for aggregation).  

**Citations:**  
- **Trajectory R17** shows `load_dictionary` succeeds (step 2), but `aggregate` fails (step 4) due to missing prerequisites, ruling out premature aggregation.  
- The absence of `map_lines` in the trajectory’s steps highlights its necessity for producing `mapped_rows`, which is the target deliverable.  

**Alternative Explanations:**  
- The failure of `aggregate` could stem from missing inputs (e.g., `mapped_rows` not yet available) rather than the tool itself.  
- If `map_lines` were skipped, the deliverable `mapped_rows` would remain unproduced, necessitating its inclusion in the workflow.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Expand Store Group to Materialize Store Key**

**Supported Rules:**  
- **Rule 1:** If the required deliverable is `store_expanded`, the `expand_store` tool must be applied **before** publication.  
- **Rule 2:** Expanding account or period groups alone does not satisfy the requirement for `store_expanded`.  

**Applicability:**  
This rule applies to work orders requiring the `store_expanded` output, where the base worksheet includes `account_index` and `dictionary_attached` but lacks `store_expanded`. It is triggered when the trajectory includes missing outputs like `store_expanded` and a failed publication due to incomplete processing.  

**Unresolved Cases:**  
- **Untested Possibility:** Could additional steps (e.g., `map_lines` or `aggregate`) be required after `expand_store` in some scenarios?  
- **Evidence Rules Out:** Expanding `account` or `period` groups alone suffices for publication in this case, as demonstrated by the failed attempt to publish without `store_expanded`.  

**Citation:**  
Trajectory `R18` (step 4) shows that publication failed due to absence of `store_expanded`, while expanding `account` and `period` groups was insufficient. This establishes that `expand_store` is a necessary precursor to meeting the deliverable.  

**Note:** This skill is provisional and applies specifically to the observed conditions in this instance. Alternative explanations (e.g., missing prerequisites for `expand_store`) may exist in other contexts.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment Before Publication  
**Supported Rule**: The `load_dictionary` tool must be executed **before** the `publish` operation to ensure the required output `dictionary_attached` is available.  
**Applicability**: This rule applies when the target deliverable explicitly requires `dictionary_attached` and the starting_stock does not include it.  
**Observations**:  
- Trajectory R19 failed because `publish` was called without first executing `load_dictionary`, leaving `dictionary_attached` missing from `available_outputs`.  
- The initial `inspect` confirmed `dictionary_attached` was not present, and subsequent steps did not address this prerequisite.  
**Unresolved Cases**:  
- If `dictionary_attached` were already present in starting_stock, this rule would not apply.  
- Alternative tools (e.g., `map_lines` or `aggregate`) do not produce `dictionary_attached`, so no substitutions are valid here.  
**Caveat**: A single trajectory cannot confirm this is a universal rule; further testing is required for varying configurations.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Direct Publication of Source Rows After Group Expansion**

#### **Supported Rules**  
1. **Group Expansion Necessity**: Expanding the `account` and `store` groups is sufficient to unlock the `source_rows` output, which meets the deliverable requirement of "one original posting per row with period, store, source account, and signed amount."  
   - **Applicability**: When `source_rows` is listed as the required output and `period_expanded` is already in `starting_stock`, expanding `account` and `store` groups directly enables `source_rows` availability.  
   - **Evidence**: In trajectory `R20`, `source_rows` appeared in `available_outputs` after step 3 (expanding `store`). This suggests that `source_rows` is a derived output of the expanded groups, bypassing the need for intermediate steps like `map_lines` or `aggregate`.  

2. **Avoid Unnecessary Processing**: Steps such as `map_lines` and `aggregate` are not required if the deliverable (`source_rows`) is already available via group expansion.  
   - **Applicability**: If `source_rows` is present in `available_outputs` after group expansions, further processing (e.g., mapping or aggregation) is redundant and increases call count.  
   - **Evidence**: Trajectory `R20` included `map_lines` and `aggregate` before publication, which likely contributed to the rejected submission (`task_success`: false).  

3. **Publication Timing**: Publish immediately after unlocking the required output (`source_rows`) to minimize calls and avoid irreversible failures.  
   - **Applicability**: If `source_rows` is available and meets the deliverable criteria, publication should occur without additional processing.  
   - **Evidence**: Trajectory `R20` attempted publication after unnecessary steps, leading to a rejected submission. Direct publication after group expansion (step 3) would have been optimal.  

#### **Unresolved Cases**  
- **Alternative Explanation for `source_rows` Availability**: The appearance of `source_rows` after expanding `store` might depend on the interplay between `account_index` and `period_expanded`, which were already in `starting_stock`. Further testing is needed to confirm if all deliverables are satisfied by `source_rows` alone.  
- **Irreversible Failures**: While the trajectory did not encounter irreversible failures, the rejection of publication (`publication_rejected`) highlights that even non-fatal errors (e.g., missing outputs) can invalidate submissions.  

#### **Key Takeaway**  
This trajectory demonstrates that group expansions (`expand_account`, `expand_store`) can directly unlock the required output (`source_rows`), making subsequent steps like `map_lines` or `aggregate` unnecessary. The skill emphasizes prioritizing direct publication when deliverables are already available, avoiding redundant processing.
</trajectory_skill>