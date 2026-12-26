<trajectory_skill id="R01">


### Provisional Skill: Store Expansion for Handoff Deliverables

**Supported Rule:**  
If the required deliverable is `store_expanded`, the `expand_store` operation is necessary to materialize the store key on records. This operation directly produces the required output without prerequisite dependencies beyond the base worksheet.

**Applicability:**  
- Observed in trajectory **R01**, where `expand_store` was applied to achieve `store_expanded`, enabling successful publication.  
- No other operations (e.g., `map_lines`, `aggregate`) were required for this specific deliverable.  

**Unresolved Cases:**  
- **Untested Possibility:** Whether `expand_store` could be skipped if the base worksheet already contained `store_expanded` (not confirmed here).  
- **Evidence-Ruled-Out Possibility:** Operations producing unrelated outputs (e.g., `mapped_rows`, `store_totals`) were unnecessary for this task, as their absence did not block publication.  

**Alternative Explanations Preserved:**  
- The trajectory included redundant inspections (`inspect` steps) that did not affect the outcome but increased call count. Future tasks should prioritize direct execution of required operations (e.g., `expand_store` → `publish`) to minimize calls.  

**Key Constraint:**  
A single example (R01) does not confirm that `expand_store` is universally required for all `store_expanded` deliverables. Further validation is needed for edge cases (e.g., nested groups, missing prerequisites).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill:  
**When the required output is `period_expanded`, apply `expand_period` after inspecting the worksheet to confirm prerequisites.**  

#### Observations:  
- The trajectory (R02) successfully achieved `period_expanded` by executing `expand_period` (Step 3), which was the required output for the work order.  
- The `inspect` step (Step 1) confirmed available outputs and resources, ensuring no prior conflicts.  
- The `expand_store` step (Step 2) was performed but not required for the target deliverable (`period_expanded`), as the publication succeeded without it.  

#### Applicability:  
- This rule applies when the target deliverable explicitly requires `period_expanded`.  
- The `inspect` step is critical to avoid redundant or conflicting operations (e.g., reusing existing outputs).  

#### Unresolved Cases:  
- **Untested Possibility:** Could `expand_store` be omitted if `store_expanded` is not part of the deliverable? The evidence does not confirm this, as the trajectory included it but the task still succeeded.  
- **Evidence Rules Out:** `expand_store` is not necessary for achieving `period_expanded` in this instance, as the publication succeeded without it.  

#### Alternative Explanations:  
- The `expand_store` step might have been included to address unrelated prerequisites (e.g., `store_expanded` was initially missing), but it was not required for the target.  
- The order of operations (e.g., `expand_store` first) may be arbitrary if expansions are independent.  

**Cited Trajectory:** R02 (Steps 1–4).
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Account Expansion for Source Code Materialization

**Supported Rule**:  
When the deliverable requires materializing original source account codes (`account_expanded`), expanding the account group via `expand_account` is a valid and efficient step. This was confirmed in trajectory **R03**, where `expand_account` directly produced the required output and enabled successful publication.

**Applicability**:  
This rule applies when:  
- The target deliverable explicitly requires `account_expanded` (as in this task).  
- No prior processing steps (e.g., `index_accounts` or `load_dictionary`) are prerequisites for `expand_account`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` be bypassed if `account_expanded` is already present in `starting_stock`?  
- **Evidence-Ruled-Out Case**: The trajectory confirms that `expand_account` is necessary here, as prior steps (e.g., `expand_store` or `expand_period`) did not produce `account_expanded`.  

**Alternative Explanations**:  
While this trajectory succeeded with `expand_account`, other paths (e.g., using `index_accounts` first) might also achieve the goal in different contexts. However, the evidence here does not rule out such alternatives.  

**Observation Cite**:  
Trajectory **R03** step 3: `expand_account` produced `account_expanded`, which was the sole required output for publication.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Direct Index Publication**

**Supported Rule**:  
If the required output (`account_index`) is generated via `index_accounts` without prerequisite failures, **publish immediately** after confirming its availability. No expansions or mappings are needed for this task.  

**Applicability**:  
- **Trajectory R04** demonstrates that `index_accounts` alone suffices to produce `account_index`, which meets the deliverable.  
- Inspection after `index_accounts` confirmed the output, enabling valid publication.  

**Unresolved Cases**:  
- Whether `dictionary_attached` (a starting_stock item) is strictly required for `index_accounts` remains untested.  
- No evidence rules out the need for `load_dictionary` if `dictionary_attached` were missing.  

**Key Observations**:  
- `expand_account`, `map_lines`, and aggregation tools are irrelevant here (evidenced by their absence in `available_outputs` post-`index_accounts`).  
- The episode’s failure to meet call efficiency (4 calls vs. minimum 2) suggests redundant inspections may be avoidable.  

**Alternative Explanations**:  
- The second `inspect` call in R04 might have been unnecessary if `index_accounts`’s output were guaranteed to be valid.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Indexing, Expanding, and Mapping for Reporting-Line Assignment

**Supported Rules:**  
- To deliver `mapped_rows` (reporting-line detail), **`index_accounts`** must first be executed to link source accounts to supplier records.  
- **`expand_account`** is required to expose `source_rows`, a prerequisite for **`map_lines`**.  
- **`map_lines`** directly produces the required `mapped_rows` output.  
- Publication succeeds only after all dependencies are satisfied and `mapped_rows` is available.  

**Applicability:**  
This sequence applies when the target deliverable explicitly requires assigning reporting lines to source accounts, and the starting stock includes `dictionary_attached` but not `source_rows` or `mapped_rows`.  

**Unresolved Cases:**  
- Whether `load_dictionary` is required before `index_accounts` (not tested here, as `dictionary_attached` was in starting_stock).  
- Alternative paths if `source_rows` were already available without `expand_account`.  

**Evidence from Trajectory R05:**  
- `index_accounts` → `account_index` (necessary for mapping).  
- `expand_account` → `source_rows` (prerequisite for `map_lines`).  
- `map_lines` → `mapped_rows` (directly satisfies the deliverable).  
- Publication succeeded after all steps, confirming the workflow.  

**Untested Possibility:**  
- Could `expand_store` or `aggregate` be skipped if the deliverable does not require store-level totals? (Not ruled out here.)  

**Ruled Out by Evidence:**  
- Skipping `index_accounts` or `expand_account` would leave `source_rows` or `account_index` missing, blocking `map_lines` (as seen in the trajectory's step-by-step success).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Dictionary-Index-Mapping Workflow**

**Supported Rule**:  
When the deliverable requires `mapped_rows` (reporting-line assignment to source accounts), the sequence **`load_dictionary` → `index_accounts` → `map_lines` → `publish`** is sufficient if the worksheet already contains `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`). This path avoids unnecessary expansions and leverages pre-existing prerequisites.

**Applicability**:  
- Confirmed by trajectory **R06**, where these steps completed the task in 4 calls (optimal).  
- `load_dictionary` and `index_accounts` establish account mappings, enabling `map_lines` to assign reporting lines.  
- Publication succeeded immediately after `map_lines`, indicating no further processing was needed for this deliverable.

**Unresolved Cases**:  
- **Untested Possibilities**: Could `expand_account` or `expand_period` be required if the worksheet lacks pre-expanded groups? (Not tested here.)  
- **Evidence-Ruled-Out**: Trajectory R06 shows that `aggregate` and `expand_store` are unnecessary for this deliverable, as their outputs (`store_totals`, `store_expanded`) were not required.  

**Alternative Explanations Preserved**:  
- Other sequences (e.g., reordering `index_accounts` and `load_dictionary`) might also work.  
- The necessity of pre-existing expanded groups (`account_expanded`, etc.) is not universally tested here.  

**Observation Citations**:  
- Trajectory R06 steps 1–4 confirm the workflow’s validity.  
- Terminal outcome: `task_success` with `correct_submission` and `qualified_call_efficiency` of 1.0.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Index, Map, Aggregate for Store Totals**

**Supported Rule**:  
To deliver `store_totals`, first index accounts (`index_accounts`), then map lines (`map_lines`), and finally aggregate (`aggregate`). This sequence ensures prerequisites are met:  
- `index_accounts` creates `account_index` (required for mapping).  
- `map_lines` produces `mapped_rows` (required for aggregation).  
- `aggregate` generates `store_totals` (the deliverable).  

**Applicability**:  
This applies when `account_index` and `mapped_rows` are initially missing, as in trajectory **R07** (observed steps 1–3). The starting_stock included expanded groups but not the processed outputs needed for aggregation.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` or `load_dictionary` affect this sequence? (Not ruled out here; trajectory R07’s success did not require them.)  
- **Evidence-Ruled-Out**: Expansions (`expand_*`) were unnecessary here because their outputs (`account_expanded`, etc.) were already in starting_stock.  

**Alternative Explanations**:  
Other trajectories might require expansions or different ordering if prerequisites are missing. This rule is provisional and specific to cases where `account_index` and `mapped_rows` are not preloaded.  

**Cited Trajectory**: R07 (steps 1–4, terminal success).
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Account Expansion Enables Source Rows

**Observations from Trajectory R08:**  
- Expanding the account group (`expand_account`) generated the `source_rows` required for the deliverable.  
- `source_rows` became available in `available_outputs` *after* `expand_account` was executed, enabling successful publication.  
- Expanding store (`expand_store`) and period (`expand_period`) alone did not produce `source_rows`, but were prerequisites for account expansion (indirectly).  

**Supported Rule:**  
To fulfill a deliverable requiring `source_rows`, expanding the account group is necessary. This step unlocks the original postings needed for the worksheet.  

**Applicability:**  
- When the required output is `source_rows` and it is missing from the starting stock, use `expand_account` to generate it.  
- Avoid redundant expansions (e.g., `expand_store` or `expand_period` without account expansion) unless the deliverable explicitly requires those groupings.  

**Unresolved Cases:**  
- Whether `source_rows` could be generated via alternative paths (e.g., mapping or aggregation) remains untested.  
- The necessity of expanding store/period first is unconfirmed; this trajectory succeeded without testing their independence.  

**Evidence Rules Out:**  
- Expanding store or period alone suffices to produce `source_rows` (noted in `available_outputs` after `expand_account`, not earlier).  

**Alternative Explanations Preserved:**  
- Other sequences (e.g., `expand_account` first) might also work, but this trajectory confirms account expansion is critical.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule:**  
When the target is to attach the account dictionary (`dictionary_attached`), the `load_dictionary` tool must be applied **after** ensuring the worksheet is in a state where the dictionary can be attached. In this case, expanding the account group (`expand_account`) was a prerequisite to generate `account_expanded` and `source_rows`, which may be necessary for the dictionary attachment process.

**Applicability:**  
- **Established by Observations (Trajectory R09):**  
  - The required output `dictionary_attached` was achieved by calling `load_dictionary` after `expand_account` (which produced `account_expanded` and `source_rows`).  
  - No prior use of `index_accounts` or `map_lines` was needed here, as the deliverable only required dictionary attachment.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `load_dictionary` could be applied directly without prior `expand_account` (if `source_rows` were already available via starting_stock).  
- **Ruled Out:** The need for `aggregate`, `map_lines`, or `index_accounts` in this specific task, as they were not required to meet the deliverable.  

**Unresolved Cases:**  
- A single example (R09) cannot confirm whether `expand_account` is universally required for `load_dictionary` or if alternative paths (e.g., pre-existing `source_rows`) could bypass it.  
- Alternative explanations (e.g., `expand_account` being a redundant step in this case) remain plausible without further evidence.  

**Preserved Alternatives:**  
- If future tasks show `load_dictionary` can succeed without `expand_account`, this rule would need revision.  
- The dependency on `expand_account` may be specific to the initial worksheet state in R09.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: `map_lines` requires `source_rows` from `expand_account` to produce `mapped_rows` for deliverables needing reporting-line assignment.

**Observations from Trajectory R10:**
- `expand_account` (Step 3) generated `source_rows`, a prerequisite for `map_lines` (Step 4) to produce `mapped_rows`, which fulfilled the deliverable.
- `index_accounts` (Step 2) and `expand_period` (Step 1) were performed but not required for this specific deliverable (their outputs were unused).
- `publish` succeeded only after `mapped_rows` was available, confirming it as the final required output.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Untested:** Whether `expand_store` or `aggregate` could indirectly contribute to `mapped_rows` (not tested here).
- **Ruled Out:** Expanding `period` or indexing accounts was unnecessary for this task, as their outputs were not used in the successful path.

**Applicability:**
- This rule applies when the deliverable explicitly requires `mapped_rows` and `source_rows` are not already present in `starting_stock`.
- Alternative paths (e.g., using pre-indexed accounts) remain untested and should not be assumed.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Period Expansion Prerequisites

**Supported Rule:**  
Expanding a period group (`expand_period`) requires completing prior operations that provide necessary data dependencies. In this case, attempting `expand_period` after `load_dictionary` and `index_accounts` but before mapping or aggregation caused the operation to void the candidate. This suggests that `expand_period` depends on outputs like `mapped_rows` or `store_expanded`, which were not yet available.

**Applicability:**  
- **Confirmed:** The trajectory establishes that `expand_period` cannot be applied when prerequisite data (e.g., mapped records or aggregated totals) is missing.  
- **Untested:** It is unclear whether `expand_period` would succeed if executed after `map_lines` or `aggregate`, as those steps were not attempted in this case.  

**Unresolved Cases:**  
- Whether `expand_period` depends on `mapped_rows` or `store_totals` specifically.  
- If alternative orders (e.g., `map_lines` → `expand_period`) could avoid voiding the candidate.  

**Observations from R11:**  
- After `load_dictionary` (producing `dictionary_attached`) and `index_accounts` (producing `account_index`), `expand_period` failed with `candidate_void`.  
- No `mapped_rows` or `store_expanded` were present, indicating missing prerequisites for period expansion.  

**Alternative Explanations:**  
- The failure might also stem from insufficient work units or incorrect grouping keys for aggregation, though these were not explicitly tested.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Load Dictionary Before Indexing Accounts

**Observations from Trajectory R12**  
- The `index_accounts` operation failed (voided the candidate) when executed without first attaching the account dictionary via `load_dictionary`.  
- The required output `account_index` was never completed, despite expanding `account_expanded` and `source_rows`.  
- The `load_dictionary` tool was not used in the sequence, suggesting a missing prerequisite for `index_accounts`.  

**Established Rule**  
To produce the `account_index`, the account dictionary must be attached to the workbook using `load_dictionary` before invoking `index_accounts`. This ensures the mapping of source accounts to supplier keys is possible.  

**Untested Possibility**  
The trajectory does not confirm whether `index_accounts` could succeed if `load_dictionary` were executed first.  

**Evidence-Ruled-Out Case**  
The failure of `index_accounts` when `dictionary_attached` was absent rules out the possibility that `index_accounts` can function without the dictionary.  

**Alternative Explanations**  
- The `source_rows` might have contained sufficient metadata, but the evidence does not support this.  
- The `expand_account` step may have been insufficient without the dictionary.  

**Applicability**  
This rule applies to tasks requiring `account_index` as a deliverable. Future steps must prioritize `load_dictionary` before `index_accounts`.  

**Unresolved Cases**  
- Whether `load_dictionary` is required for other operations (e.g., `map_lines`).  
- If the dictionary is already present in the base worksheet (not tested here).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Account Group Expansion Dependency

**Supported Rule**:  
Expanding an account group (`expand_account`) requires prior completion of the account index (`account_index`). In trajectory **R13**, attempting `expand_account` immediately after inspecting the worksheet failed, voiding the candidate. This suggests the absence of a prerequisite (e.g., `account_index`) or unresolved dependencies for `expand_account`.

**Applicability**:  
- **Established**: The evidence rules out expanding `account` groups without addressing prerequisites like `index_accounts` or `dictionary_attached`.  
- **Untested Possibility**: The account index might not be strictly required if the `dictionary_attached` (already in starting_stock) implicitly provides necessary mappings.  

**Unresolved Cases**:  
- Whether `index_accounts` or `load_dictionary` must precede `expand_account` is untested here.  
- Alternative paths (e.g., `map_lines` → `aggregate`) may also influence `expand_account` viability.  

**Cited Trajectory**:  
- **R13**: `expand_account` failed after `expand_store` succeeded, indicating group-specific prerequisites.  

**Action Guidance**:  
Prioritize `index_accounts` or verify `dictionary_attached` completeness before attempting `expand_account`. Avoid assuming `expand_account` is independent of other indexing steps.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Prerequisite Validation for Dictionary Attachment

**Supported Rule**:  
The `load_dictionary` tool requires the `account_index` output to be present before it can succeed. Observations from trajectory **R14** confirm this: attempting `load_dictionary` without first building `account_index` via `index_accounts` resulted in irreversible failure (voided candidate). This aligns with the public instruction that "applying an operation with a missing prerequisite" voids the candidate.

**Applicability**:  
- **Untested Possibility**: If `index_accounts` is executed before `load_dictionary`, the latter might succeed (not ruled out by evidence).  
- **Confirmed Failure**: `load_dictionary` cannot be applied when `account_index` is missing, as seen in step 4 of R14.  

**Unresolved Cases**:  
- Whether `load_dictionary` depends on other prerequisites (e.g., `expand_account`) remains untested.  
- The trajectory does not confirm if `index_accounts` alone is sufficient for `load_dictionary` (other dependencies might exist).  

**Alternative Explanations**:  
- The failure in R14 could theoretically stem from a missing `dictionary_attached` prerequisite, but this is contradicted by the initial state listing `dictionary_attached` in `starting_stock`.  

**Preserved Dependency Chain**:  
`index_accounts` → `account_index` → `load_dictionary` (tentative).
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Prerequisite Validation for Mapping Operations

**Supported Rule:**  
Before applying `map_lines`, verify the presence of `source_rows` in available outputs. This step is critical because `map_lines` requires `source_rows` as a prerequisite, and its absence voids the candidate.

**Applicability:**  
In trajectory **R15**, the agent attempted `map_lines` without confirming `source_rows` existed. The initial `available_outputs` (including starting_stock) did not list `source_rows`, and the operation failed as a result. This establishes that `map_lines` cannot proceed without `source_rows`.

**Untested Possibility:**  
It is unclear whether `source_rows` could be derived from `base_worksheet` or another untested operation. The evidence does not rule out alternative pathways to generate `source_rows`, but none were attempted here.

**Unresolved Cases:**  
- Whether `base_worksheet` implicitly contains `source_rows` (not confirmed by available_outputs).  
- If `source_rows` could be generated via an untried tool or expansion step.  

**Observations from R15:**  
- `source_rows` was explicitly missing from `available_outputs` at the time of `map_lines` execution.  
- The irreversible failure occurred because `map_lines` was applied without its prerequisite.  
- The agent had 6 work units and 6 remaining calls after `index_accounts`, but no steps were taken to resolve the missing `source_rows`.  

**Actionable Insight:**  
Future tasks must prioritize checking for prerequisites like `source_rows` before invoking operations such as `map_lines`. This avoids voiding candidates and ensures efficient use of work units.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Index Accounts Before Mapping Lines

**Supported Rule**:  
In this instance, attempting to map lines (`map_lines`) without first indexing accounts (`index_accounts`) resulted in **candidate voiding** (observed in step 4 of trajectory R16). This suggests a potential dependency: **`index_accounts` may be a prerequisite for `map_lines`**. The failure occurred despite `source_rows` being available, implying other unmet prerequisites (e.g., missing `account_index`) could have triggered the error.

**Applicability**:  
This rule applies to cases where `map_lines` is called before `index_accounts`, based on the observed failure in R16. However, this is derived from a single trajectory and cannot confirm a universal dependency. Alternative explanations (e.g., incomplete data formatting, missing expansions) remain unresolved.

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**: Directly calling `map_lines` without `index_accounts` in this configuration leads to failure (as per R16).  
- **Untested**: Whether `index_accounts` is universally required for `map_lines` across all configurations, or if other steps (e.g., `load_dictionary`) could substitute for it.  

**Observations Cited**:  
- Trajectory R16: `map_lines` failed after `expand_account` and `load_dictionary`, but without `index_accounts` (which was not called).  
- The `available_outputs` before `map_lines` included `source_rows` but not `account_index`, suggesting a missing prerequisite.  

**Note**: This skill emphasizes testing dependencies between `index_accounts` and `map_lines` in future tasks, while preserving the possibility that alternative workflows (e.g., with pre-indexed accounts) might succeed.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Map Lines Before Aggregation**

**Supported Rule**:  
If the deliverable requires `mapped_rows` (e.g., reporting-line detail), **`map_lines` must be executed before any aggregation**. The trajectory shows that attempting `aggregate` without first producing `mapped_rows` voids the candidate, as aggregation likely depends on mapped data.

**Applicability**:  
- **Ruled Out**: Using `aggregate` directly after `index_accounts` (as in trajectory R17) is invalid. The error occurred because `aggregate` likely requires `mapped_rows` as input, which was not yet generated.  
- **Untested Possibility**: Whether `aggregate` could be used *after* `map_lines` to produce `store_totals` (if required) remains untested in this case.  

**Unresolved Cases**:  
- No evidence confirms whether `aggregate` is required for this deliverable (the target is `mapped_rows`, not `store_totals`).  
- Alternative paths (e.g., reordering `expand_*` operations) are not evaluated here.  

**Observations from R17**:  
- `index_accounts` succeeded but did not enable `aggregate`.  
- `aggregate` failed with irreversible void, indicating a missing prerequisite (likely `mapped_rows`).  

**Preserved Alternatives**:  
- The necessity of `map_lines` for this task is inferred but not explicitly validated in this trajectory.  
- Other dependencies (e.g., `expand_store` or `load_dictionary`) are not shown to affect this rule.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Work Order `ledger-r10-training-18`

**Supported Rule:**  
To achieve the required output `account_expanded` (materializing original source account codes), the **`expand_account`** tool must be applied. This is inferred from the work order's target and the fact that `account_expanded` is explicitly listed as the required output. The trajectory shows that the publication failed despite expanding `store` and `period`, which do not produce `account_expanded`.

**Observations Establishing Applicability:**  
- The work order explicitly requires `account_expanded` as the deliverable.  
- In trajectory **R18**, the agent expanded `store` and `period` (producing `store_expanded` and `period_expanded`) but did not apply `expand_account`, leading to a failed publication. This confirms that the required output was unmet without using `expand_account`.

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `expand_account` would succeed if applied (e.g., if prerequisites like `account_index` or `dictionary_attached` are already present).  
- **Ruled Out:** Expanding `store` or `period` fulfills the requirement for `account_expanded` (trajectory R18 explicitly shows this does not occur).

**Alternative Explanations Preserved:**  
- The agent may have misordered steps (e.g., applying `expand_account` earlier).  
- The `account_index` or `dictionary_attached` might have been incomplete, but this is not confirmed by the trajectory.  

**Key Takeaway:**  
The required output `account_expanded` can only be achieved by applying `expand_account`. Other expansions (e.g., `store`, `period`) do not fulfill this requirement.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Account Index Handoff Workflow

**Supported Rules:**
- **Expand Account First:** To generate the `account_index`, the `expand_account` tool must be applied first to expose `source_rows` (observed in trajectory R19, step 2). This unlocks the prerequisite data for indexing.
- **Index Accounts Next:** After obtaining `source_rows`, the `index_accounts` tool must be executed to produce the required `account_index` output (missing in R19, leading to publication failure).
- **Publish Only When Ready:** Publication succeeds only when the `account_index` is present in `available_outputs` (R19 failed because this output was ungenerated).

**Applicability:**
- This sequence applies to work orders targeting `account_index` delivery. The trajectory confirms that skipping `index_accounts` (as in R19) results in incomplete output, invalidating publication.

**Unresolved Cases:**
- **Alternative Paths?** The evidence does not rule out other dependencies (e.g., `load_dictionary` or `map_lines`). However, R19’s failure occurred before these tools were invoked, so their relevance remains untested.
- **Resource Constraints?** The trajectory used 4 calls but the minimum was 3. It is unclear if skipping `inspect` (step 3) or reordering steps could reduce calls without error.

**Key Observations:**
- Trajectory R19: `expand_account` succeeded (step 2), but `account_index` was absent when `publish` was attempted (step 4). This establishes that `index_accounts` is a mandatory intermediate step.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**If `source_rows` is available in the worksheet and no further processing is required for the deliverable, publish immediately.**  

#### Observations from Trajectory R20:  
- **Established Conditions**:  
  - `source_rows` became available after step 3 (`expand_account`), indicating the prerequisite for the deliverable was met.  
  - The publication attempt at step 6 failed, but this occurred after additional steps (`map_lines`, `aggregate`) were applied, which may have introduced unnecessary complexity or conflicts.  

- **Untested Possibility**:  
  - Publishing at step 3 (when `source_rows` was first available) might have succeeded, as the deliverable explicitly required `source_rows` and no further processing steps were mandated.  

- **Evidence-Ruled-Out Cases**:  
  - Applying `aggregate` or `map_lines` before publication is unnecessary if `source_rows` already satisfies the deliverable. The failed publication at step 6 suggests these steps did not improve compliance with the target.  

#### Applicability:  
This rule applies when the deliverable explicitly requires `source_rows` and no further transformations are mandated. It avoids redundant processing and aligns with the "fewest calls" objective.  

#### Unresolved Cases:  
- Whether intermediate steps like `map_lines` or `aggregate` are required for implicit deliverable criteria (e.g., formatting, grouping) not explicitly stated in the work order.  
- Whether `source_rows` alone suffices for the target or if additional metadata (e.g., mapped lines) is implicitly required.  

**Citation**: Trajectory R20 (steps 3–6).
</trajectory_skill>