<trajectory_skill id="R01">


### Provisional Skill: Period Expansion for Key Materialization

**Established Rule**:  
In the context of materializing a period key on the worksheet (target: `period_expanded`), expanding the period group (`expand_period`) is sufficient to satisfy the required output when no further dependencies exist. This was confirmed in trajectory **R01**, where `expand_period` directly produced `period_expanded` and allowed successful publication.

**Applicability**:  
- **Untested Possibilities**: Other workflows may require additional steps (e.g., `map_lines` or `aggregate`) if the deliverable depends on mapped or aggregated data. This case does not rule out such dependencies.  
- **Ruled Out**: The need for `account_expanded`, `store_expanded`, or `index_accounts` was unnecessary here, as the task did not require account/store group operations or batch indexing.  

**Unresolved Cases**:  
A single example cannot confirm that `expand_period` is universally sufficient. Alternative explanations (e.g., hidden dependencies on other outputs) remain plausible without further evidence.  

**Cited Trajectory**:  
- **R01**: `expand_period` → `period_expanded` (step 2), followed by publication (step 4). No conflicts or voided operations observed.  

**Preservation of Alternatives**:  
Other paths (e.g., inspecting first, then expanding) may also succeed, but this trajectory demonstrates that direct expansion of the period group meets the deliverable with minimal calls.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Account Handoff Tasks

**Supported Rule:**  
When the required output is `account_expanded`, **use `expand_account`** to materialize source account codes. This action is necessary to fulfill the target of the work order. The trajectory confirms that completing `expand_account` (step 3) directly contributed to the accepted publication (step 4).

**Applicability:**  
- This rule applies to tasks where the deliverable explicitly requires `account_expanded` and the worksheet lacks it initially.  
- The example demonstrates that `expand_account` must be performed **before publication**, as it generates the required output.  

**Unresolved Cases:**  
- **Untested Possibility:** Other expansions (e.g., `expand_period`) may be performed independently but are not strictly required for the target. The trajectory includes `expand_period` (step 2), but its necessity for the deliverable is unconfirmed.  
- **Evidence Rules Out:** Using `expand_account` is mandatory for this task. The trajectory shows that skipping it would fail to meet the deliverable, as `account_expanded` is explicitly required.  

**Observations from Trajectory R02:**  
- `expand_account` (step 3) produced `account_expanded`, which was validated by the publication (step 4).  
- `expand_period` (step 2) did not contribute to the required output but was executed without penalty.  
- Inspection (step 1) revealed initial available outputs, enabling informed tool selection.  

**Alternative Explanations Preserved:**  
- The order of expansions (e.g., `expand_period` before `expand_account`) may be reordered without affecting success, as independent operations are allowed.  
- The `inspect` step is optional but useful for verifying prerequisites.  

**Key Constraint:**  
A single example (R02) cannot establish universal rules. For instance, `expand_period` might be required in other scenarios, but this case does not confirm that. Always verify dependencies against the work order’s specific requirements.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: Expand Store to Materialize Store Key

**Supported Rule:**  
To achieve the required output `store_expanded` (materializing the store key on records), the `expand_store` tool **must be called**. This is confirmed by the trajectory where `expand_store` directly produced the required output (`store_expanded`), enabling successful publication.

**Applicability:**  
- **Required Output:** `store_expanded` is explicitly needed for the task.  
- **Prerequisite:** No prior expansion steps (e.g., `expand_account`, `expand_period`) are strictly required to call `expand_store`, as expansions are independent per the public instructions. However, the trajectory included these steps, but they did not affect the success of `expand_store`.  

**Unresolved Cases:**  
- **Alternative Paths:** The trajectory used 4 calls (including unnecessary expansions), but the minimum required was 4. This suggests that while `expand_store` is critical, other steps (e.g., `expand_period`, `expand_account`) might not be mandatory but were included in this instance.  
- **Dependency Assumptions:** The public interface does not confirm dependencies between expansions, so alternative explanations (e.g., `expand_store` requiring prior expansions) remain untested.  

**Observations from Trajectory R03:**  
- `expand_store` produced `store_expanded`, fulfilling the task.  
- Other expansions (`expand_period`, `expand_account`) were performed but not required for success.  
- Publication succeeded after `expand_store`, confirming it as the necessary step.  

**Untested Possibility:**  
- Could `expand_store` be called directly without prior expansions? The evidence does not rule this out, but it was not tested in this trajectory.  

**Evidence Rules Out:**  
- Any action that voids the candidate (e.g., reusing `expand_store` after publication) or attempting unneeded steps (e.g., `aggregate` without `mapped_rows`).  

**Conclusion:**  
Focus on calling `expand_store` to generate `store_expanded`. Other expansions are optional and may vary by case.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Direct Indexing for Account Handoff**

**Supported Rule**:  
If the target deliverable is the `account_index` (linking source accounts to supplier keys) and the starting stock includes `base_worksheet` and `dictionary_attached`, then **index_accounts** is the required processing step. Publication succeeds once `account_index` is available.

**Applicability**:  
- Observed in trajectory **R04**:  
  - `index_accounts` produced `account_index` directly (no intermediate steps like `expand_account` or `map_lines` were needed).  
  - Publication succeeded after `account_index` was present, confirming it met the deliverable.  

**Unresolved Cases**:  
- **Untested Possibility**: Scenarios where `index_accounts` depends on prior expansions (e.g., `expand_account`) or mappings.  
- **Evidence-Ruled-Out**: No need for `map_lines`, `aggregate`, or expansions in this specific task, as `account_index` was generated directly from the base worksheet and dictionary.  

**Constraints**:  
- This rule applies only when `account_index` is the sole required output and starting stock includes prerequisites.  
- A single example cannot confirm universal applicability; other tasks may require additional steps.  

**Citation**: Trajectory **R04** (steps 2–4: `index_accounts` → `account_index` → `publish`).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Index Accounts, Expand Store, Map Lines, Publish**

**Supported Rules:**  
- **Index accounts** (`index_accounts`) must precede **mapping lines** (`map_lines`) to ensure account records are indexed for assignment.  
- **Expand store** (`expand_store`) is required to expose `source_rows` needed as input for `map_lines`.  
- **Map lines** (`map_lines`) directly produces the required `mapped_rows` deliverable.  
- **Publish** (`publish`) is valid once `mapped_rows` is available and no further processing is needed.  

**Applicability:**  
This sequence applies when the target is to assign reporting lines to postings (`mapped_rows`), and the initial worksheet includes `account_expanded`, `period_expanded`, and `dictionary_attached` but lacks `source_rows` and `account_index`.  

**Unresolved Cases:**  
- Whether `expand_account` or `expand_period` is ever required for this task (not needed here, but untested).  
- Alternative orders of `index_accounts` and `expand_store` (e.g., could `expand_store` precede `index_accounts`? Unconfirmed).  

**Evidence from Trajectory R05:**  
- `index_accounts` → `account_index` (prerequisite for mapping).  
- `expand_store` → `source_rows` (input for `map_lines`).  
- `map_lines` → `mapped_rows` (delivered via `publish`).  
- No need for `aggregate` or `load_dictionary` in this case.  

**Untested Possibility:**  
- Could `expand_account` or `expand_period` be omitted if their expansions are already implicit in the base worksheet? (Not ruled out here.)  

**Ruled Out by Evidence:**  
- Expanding account/period groups is unnecessary for this task when `account_expanded` and `period_expanded` are already present in the starting stock.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill:  
**Assign reporting lines to source accounts using `map_lines` after loading the account dictionary and indexing accounts.**

#### Observations:  
- The trajectory successfully achieved the target deliverable (`mapped_rows`) by applying `map_lines` after prerequisite steps:  
  1. `load_dictionary` (attached the account dictionary).  
  2. `index_accounts` (linked source accounts to supplier keys).  
  3. `map_lines` (assigned reporting lines to postings).  
- Publication succeeded only after `mapped_rows` was available, confirming this output satisfies the work order.  

#### Applicability:  
- This sequence is required when the deliverable explicitly demands **reporting-line detail** on source accounts.  
- Prerequisites (`load_dictionary`, `index_accounts`) ensure data alignment for `map_lines` to function correctly.  

#### Unresolved Cases:  
- **Untested possibility**: Could `map_lines` bypass `index_accounts` if the supplier batch already contains indexed accounts?  
- **Evidence rules out**: Aggregation (`aggregate`) or expansion tools (`expand_*`) are unnecessary here, as the deliverable does not require grouped totals or nested data access.  

#### Trajectory Reference:  
- **ID**: R06  
- **Key steps**: `load_dictionary` → `index_accounts` → `map_lines` → `publish` (all successful).  
- **No alternative explanations** are supported by this trajectory.  

This skill assumes the supplier batch lacks pre-indexed accounts and the dictionary must be attached first. Further testing would validate if these prerequisites are universally required.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Store Close Schedule Processing

**Supported Rule**:  
When the target is to deliver one signed total per period, store, and reporting line (i.e., `store_totals`), the required processing sequence is:  
1. **Index accounts** (`index_accounts`) to link source accounts to supplier records.  
2. **Map lines** (`map_lines`) to assign reporting lines to postings.  
3. **Aggregate** (`aggregate`) to produce grouped totals.  
4. **Publish** (`publish`) once `store_totals` is available.  

**Applicability**:  
This sequence is valid when:  
- The starting_stock includes `source_rows`, expanded groups (`account_expanded`, `period_expanded`, `store_expanded`), and the dictionary is attached (`dictionary_attached`).  
- No prior processing steps (e.g., `index_accounts`, `map_lines`) have been applied, as these are single-use operations.  

**Observations from R07**:  
- Initial missing outputs: `account_index`, `mapped_rows`, `store_totals`.  
- After `index_accounts`, `map_lines`, and `aggregate`, all required outputs were fulfilled.  
- Publication succeeded with 4 calls (optimal for this case).  

**Unresolved Cases**:  
- **Untested possibilities**: Could `expand_account`/`expand_period`/`expand_store` be required if starting_stock lacked expanded groups? (Not tested here, as they were already present.)  
- **Evidence rules out**: No need to call `load_dictionary` or `inspect` in this scenario, as the dictionary was already attached, and processing steps were deterministic.  

**Alternative Explanations**:  
- If `source_rows` were missing, `map_lines` might fail.  
- If `account_index` were incomplete, `aggregate` might produce invalid totals.  

**Caveat**: A single trajectory cannot confirm this as an *always* rule. Other configurations (e.g., missing expanded groups, unattached dictionaries) may require different steps.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expansion Sequence for Source Rows Availability

**Established Rules:**  
- Expanding the **period**, **account**, and **store** groups in sequence (as observed in trajectory R08) enables the availability of `source_rows`, a required output for publication.  
- The successful publication in this case depended on completing these expansions before invoking `publish`.  

**Applicability:**  
- This sequence is valid when the worksheet requires `source_rows` and the initial state lacks them. The expansions unlock nested data necessary for the deliverable.  

**Unresolved Cases:**  
- **Untested Possibility:** Alternative expansion orders (e.g., `expand_store` first) or other methods to generate `source_rows` (e.g., via `map_lines` or `index_accounts`) are not ruled out by this trajectory.  
- **Evidence-Ruled-Out Case:** The trajectory confirms that skipping any of the three expansions (`period`, `account`, `store`) would leave `source_rows` unavailable, as observed in the initial state (`initially_missing_outputs`).  

**Caveats:**  
- A single trajectory cannot establish that this sequence is universally required. Other workflows might achieve the same result through different operations or prerequisites.  
- The necessity of expansions depends on the worksheet's structure, which is not fully specified here.  

**Trajectory Reference:**  
- **R08** demonstrates that completing `expand_period`, `expand_account`, and `expand_store` in sequence (steps 1–3) made `source_rows` available, enabling a successful `publish` (step 4).
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Dictionary Handoff (Trajectory R09)

**Established Rules:**
- **`load_dictionary` is necessary** to achieve the `dictionary_attached` required output for this task. The trajectory confirms this step directly contributed to task success (observed in step 3 with `dictionary_attached` appearing in available outputs).

**Applicability:**
- This rule applies when the work order explicitly targets attaching an account dictionary (e.g., "Dictionary handoff" tasks). The `load_dictionary` tool is the only confirmed method to produce `dictionary_attached` in this instance.

**Untested Possibilities:**
- Whether **other tools** (e.g., `index_accounts`, `map_lines`) could indirectly enable `dictionary_attached` via dependencies. These were not tested here, as the task succeeded without them.

**Evidence-Ruled-Out Cases:**
- **Redundant expansions** (e.g., `expand_store` in step 2) are not required for this specific task. While the trajectory included this step, the task succeeded without relying on its output (`source_rows` or `store_expanded`). This suggests such expansions are **optional** in this context, though their purpose in broader workflows remains untested.

**Unresolved Cases:**
- The trajectory does not clarify whether `expand_store` was a mistake or a preparatory step for unobserved subsequent tasks. Alternative explanations (e.g., the expansion was part of a larger workflow) are preserved.

**Caveat:**
- A single trajectory cannot confirm `load_dictionary` as an **always-necessary** step or rule out other tools. Further evidence is needed to generalize beyond this instance.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Reporting-line Assignment Workflow

**Supported Rule:**  
To deliver original postings with reporting lines assigned to source accounts (`mapped_rows`), perform the sequence:  
1. `expand_account` (to access account group data)  
2. `index_accounts` (to link source accounts to supplier records)  
3. `expand_store` (to expose store group data)  
4. `map_lines` (to assign reporting lines to postings)  
5. `publish` (once `mapped_rows` is available).  

**Applicability:**  
This sequence applies when:  
- The starting_stock includes `period_expanded` and `dictionary_attached` (as in trajectory R10).  
- The deliverable requires `mapped_rows` as the final output.  
- No prior processing steps (e.g., `aggregate` or `expand_period`) are required for the target.  

**Observations from R10:**  
- `expand_account` and `index_accounts` enabled account data linkage.  
- `expand_store` revealed `source_rows`, a prerequisite for `map_lines`.  
- `map_lines` directly produced the required `mapped_rows`, enabling publication.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Alternative sequences (e.g., reordering `expand_store` and `index_accounts`) or using `load_dictionary` instead of relying on starting_stock.  
- **Ruled Out:** Use of `aggregate` or `expand_period` in this case, as they were irrelevant to the deliverable (`store_totals` and period groups were not required).  

**Reservations:**  
This rule is provisional and context-dependent. Other trajectories may require different steps (e.g., if `source_rows` were missing or `dictionary_attached` was not preloaded).
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Account Expansion Prerequisites

**Supported Rule**:  
To successfully execute `expand_account`, the worksheet must first contain `mapped_rows` (produced by `map_lines`) or `source_rows`. The trajectory shows that attempting `expand_account` without these prerequisites results in irreversible failure (candidate void).

**Applicability**:  
- **Required Precondition**: `map_lines` or `source_rows` must be present before calling `expand_account`.  
- **Observed Failure**: In trajectory **R11**, `expand_account` was called after `load_dictionary` and `index_accounts`, but without `mapped_rows` or `source_rows`, leading to voiding.  

**Unresolved Cases**:  
- The exact dependency between `source_rows`/`mapped_rows` and `expand_account` is not explicitly documented in the tool descriptions.  
- Alternative explanations (e.g., `account_index` or `dictionary_attached` being sufficient) are not ruled out by this evidence.  

**Actionable Insight**:  
Future tasks requiring `account_expanded` should prioritize verifying the presence of `mapped_rows` (via `map_lines`) or `source_rows` before invoking `expand_account`. This avoids voiding the candidate due to missing prerequisites.  

**Cited Evidence**:  
- Trajectory **R11** step 4: `expand_account` failed with irreversible failure after `index_accounts`, indicating missing prerequisites.  
- Initial missing outputs included `source_rows`, suggesting they were not present in the base worksheet.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Account Index Prerequisite

**Supported Rule**:  
To generate the `account_index` via `index_accounts`, the `dictionary_attached` output must first be present on the worksheet. This is inferred from the failure in trajectory **R12**, where calling `index_accounts` without attaching the dictionary caused irreversible voiding of the candidate.

**Applicability**:  
This rule applies when the work order requires `account_index` as a deliverable. The evidence from R12 confirms that missing `dictionary_attached` (not listed in starting_stock or generated via `load_dictionary`) invalidates `index_accounts`.

**Unresolved Cases**:  
- Whether other prerequisites (e.g., `mapped_rows`, `account_expanded`) are also required for `index_accounts` remains untested in this case.  
- The trajectory does not confirm if `load_dictionary` could have been used to satisfy the missing `dictionary_attached` before `index_accounts`.

**Observations**:  
- In R12, `index_accounts` failed with `candidate_void` after expanding `account` and `store` groups but without attaching the dictionary.  
- The starting_stock and steps omitted `load_dictionary`, leaving `dictionary_attached` unproduced.  

**Alternative Explanations**:  
While the dictionary is ruled out as a prerequisite here, other dependencies (e.g., `source_rows` or `period_expanded`) might also be necessary for `index_accounts` but were not tested in this trajectory.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Store Expansion Prerequisites

**Observations:**  
- In trajectory R13, attempting `expand_store` immediately after `expand_period` resulted in a voided candidate.  
- The `store_expanded` output was required for the task, but the expansion failed despite `period_expanded` being available.  

**Supported Rules:**  
1. **Expansion Order Dependency:**  
   - `expand_store` likely requires prior completion of `index_accounts` or `expand_account` (to materialize account keys). The failure suggests these prerequisites were unmet.  
   - Evidence: The trajectory omitted `index_accounts` or `expand_account` before `expand_store`, which may be necessary to resolve store keys.  

2. **Single-Use Processing:**  
   - Once `expand_store` is attempted and voided, no further actions are permitted. The agent must avoid invalid operations early to preserve work units.  

**Untested Possibilities:**  
- Could `expand_store` succeed if `expand_account` or `index_accounts` were completed first? (Not confirmed by this trajectory.)  
- Might `load_dictionary` (already in starting_stock) influence store expansion? (Unexplored here.)  

**Unresolved Cases:**  
- The exact prerequisites for `expand_store` are ambiguous. This trajectory only rules out the possibility of expanding store *without* prior account indexing/expansion. Alternative paths (e.g., `index_accounts` → `expand_account` → `expand_store`) remain untested.  

**Applicability:**  
- For tasks requiring `store_expanded`, prioritize `index_accounts` and `expand_account` before `expand_store`. Avoid assuming expansion order independence.  

**Cited Trajectory:**  
- R13: `expand_store` failed after `expand_period` due to unmet prerequisites (likely account-related).
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Avoid Reusing Pre-Attached Dictionary

**Supported Rule**:  
If the `dictionary_attached` output is already present in `starting_stock`, applying `load_dictionary` will void the candidate and end the order. This is confirmed by trajectory **R14**, where step 4's `load_dictionary` attempt triggered irreversible failure despite prior inspection showing `dictionary_attached` was available.

**Applicability**:  
Before invoking `load_dictionary`, inspect `available_outputs` to confirm absence of `dictionary_attached`. This prevents wasting work units on redundant operations that trigger voiding.

**Unresolved Cases**:  
- Whether other tools (e.g., `index_accounts`, `map_lines`) can be safely reused if their outputs are already present in `starting_stock` remains untested.  
- The trajectory does not clarify if `dictionary_attached` was explicitly part of `starting_stock` or implicitly derived from it.

**Observations**:  
- Trajectory **R14** shows `dictionary_attached` was in `starting_stock` (initial state), yet `load_dictionary` was called, leading to voiding.  
- The required output `source_rows` was never generated, indicating incomplete processing.  

**Alternative Explanations**:  
- The `load_dictionary` step might have been intended to update the dictionary, but the tool's description implies it only attaches a supplied dictionary, not updates.  
- The failure might have been avoidable by skipping `load_dictionary` and proceeding to `map_lines` or `expand_store` directly.  

**Preserved Dependency**:  
Publication requires `source_rows`, which depends on `mapped_rows` (produced by `map_lines`). However, this dependency was never validated in the trajectory.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Store Expansion and Mapping Prerequisites

**Observations:**  
- In trajectory **R15**, attempting `map_lines` failed due to an irreversible void, likely because **source_rows** were missing.  
- The initial `starting_stock` included `account_expanded` and `period_expanded` but **not** `store_expanded` or `source_rows`.  
- The `map_lines` tool requires **source_rows** (implied by its purpose of assigning reporting lines to postings), which are likely generated by expanding the store group via `expand_store`.  

**Supported Rules:**  
- **Necessary prerequisite:** `expand_store` must be executed before `map_lines` to generate `source_rows`.  
- **Dependency chain:** `expand_store` → `map_lines` → `aggregate` (to produce `store_totals`).  

**Applicability:**  
- If `store_expanded` is not in `available_outputs`, `source_rows` are unavailable, and `map_lines` will fail.  
- Reordering steps to expand the store group first would resolve this issue.  

**Unresolved Cases:**  
- Whether `expand_store` directly produces `source_rows` is untested in this trajectory.  
- The exact relationship between `store_expanded` and `source_rows` is inferred from tool descriptions, not explicitly validated here.  

**Alternative Explanations:**  
- The failure could also stem from missing `account_index` or `dictionary_attached`, but these were present in `available_outputs` after step 2.  
- The irreversibility of `map_lines` failure suggests a missing prerequisite, not a tool-specific error.  

**Actionable Insight:**  
Always check for `source_rows` availability via `expand_store` before invoking `map_lines`. This trajectory demonstrates that skipping `expand_store` voids the candidate, even if other prerequisites are met.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill:  
**Index accounts before mapping lines**  
- **Observations**: In trajectory R16, `map_lines` failed after `load_dictionary` succeeded. The `account_index` (produced by `index_accounts`) was never generated, suggesting it was a missing prerequisite for `map_lines`. The evidence rules out `map_lines` being executed without `account_index`, as this caused irreversible failure.  
- **Untested Possibility**: Whether `expand_account` or `expand_period` (already present in starting_stock) would resolve dependencies if `index_accounts` had been applied.  
- **Alternative Explanations**: The failure could also stem from missing `source_rows` (resolved by `expand_store`), but `source_rows` were available when `map_lines` was attempted.  

**Applicability**: This rule applies when `map_lines` is required for deliverables dependent on `account_index`.  
**Unresolved Cases**: No evidence confirms whether `index_accounts` alone suffices for `map_lines` or if additional expansions are needed.  

Cite: Trajectory R16, steps 2–4; terminal outcome `candidate_void` after `map_lines`.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Index Accounts Before Mapping Lines**

**Supported Rule:**  
To generate `mapped_rows` (the required deliverable), `index_accounts` must be executed first to establish the account index. This enables `map_lines` to assign reporting lines to source accounts. The trajectory confirms this:  
- **Observation:** `index_accounts` was successfully applied (step 2), producing `account_index`, which is a prerequisite for `map_lines`.  
- **Failure Cause:** The attempt to use `aggregate` (step 4) failed because `mapped_rows` (the input for aggregation) had not yet been generated. This rules out `aggregate` as a valid step for this task.  

**Untested Possibility:**  
Whether `map_lines` can be executed without `index_accounts` is unresolved. The evidence does not confirm this, but the task’s failure suggests it is not required.  

**Alternative Explanations:**  
- The `dictionary_attached` (from starting_stock) might implicitly provide mapping data, but this is not confirmed.  
- The `account_expanded` (from starting_stock) could contain sufficient metadata for `map_lines`, but the trajectory does not test this.  

**Applicability:**  
This rule applies when the deliverable is `mapped_rows` and `index_accounts` is in the tool list. It does not address tasks requiring `store_totals` or `account_index` as final outputs.  

**Cited Trajectory:**  
- **R17:** `index_accounts` (step 2) succeeded, but `aggregate` (step 4) failed due to missing `mapped_rows`.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Expand Store Group for Store Key Materialization

**Observations Establish:**  
- The required output `store_expanded` is necessary for publication (trajectory R18 failed publication without it).  
- Expanding the `period` and `account` groups alone (steps 2–3) did not satisfy the deliverable, as the terminal outcome indicates incomplete required outputs (`new_required_outputs_total=3`, `new_required_outputs_completed=2`).  
- The `expand_store` tool was not invoked in this trajectory, leaving `store_expanded` unproduced.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Ruled Out:** Expanding only `period` and `account` groups is insufficient to meet the deliverable (evidenced by the failed publication).  
- **Untested:** Whether `expand_store` alone (without prior expansions) would suffice, or if additional steps like `map_lines` or `aggregate` are required alongside it.  

**Applicability & Alternatives:**  
- **Supported Rule:** To achieve `store_expanded`, the `expand_store` tool must be applied.  
- **Unresolved Cases:** Whether `store_expanded` depends on prior expansions (e.g., `account_expanded` or `period_expanded`) or other processing steps.  

**Cited Trajectory:** R18 (failed publication due to missing `store_expanded`).
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Expand Store Before Indexing Accounts**

**Observations Established:**  
- Expanding the store (`expand_store`) is necessary to expose `source_rows`, a prerequisite for operations like `index_accounts` (which produces the required `account_index`).  
- The trajectory failed publication because `account_index` was never generated, despite `expand_store` being performed. This confirms that `expand_store` alone is insufficient for the deliverable.  

**Untested Possibility:**  
- The `index_accounts` tool might need to be applied *after* `expand_store` to generate `account_index`, enabling successful publication. This sequence remains untested in the trajectory.  

**Evidence-Ruled-Out Cases:**  
- Publishing before generating `account_index` (the required output) is invalid. The trajectory’s failed publication confirms this.  
- `expand_store` alone does not fulfill the work order’s target, as it only exposes data, not the indexed account mapping.  

**Alternative Explanations Preserved:**  
- The `load_dictionary` tool might be required for `index_accounts`, but its absence in the trajectory’s `starting_stock` or steps is unresolved.  
- Other group expansions (e.g., `expand_account`) might be redundant or optional for this task.  

**Applicability:**  
This skill applies to work orders requiring an `account_index` deliverable. It assumes `source_rows` must be exposed via `expand_store` before indexing. Unresolved dependencies (e.g., dictionary loading) require further testing.  

**Trajectory ID:** R19.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Store Expansion for Source Rows

**Supported Rule**:  
Expanding the store group (`expand_store`) is necessary to generate the required `source_rows` output for the deliverable. Observations from trajectory **R20** confirm that `source_rows` becomes available immediately after `expand_store` is executed (step 3), indicating this operation is a prerequisite for fulfilling the task.

**Applicability**:  
This rule applies when the deliverable explicitly requires `source_rows` and the worksheet lacks this output initially. The trajectory shows that `expand_store` is required to unlock `source_rows`, which aligns with the task’s goal of delivering one original posting per row.

**Unresolved Cases**:  
- **Untested Possibility**: Publishing after `expand_store` (step 3) might have succeeded, as `source_rows` was available at that point. The trajectory instead proceeded with unnecessary steps (`map_lines`, `aggregate`), which may have masked a valid submission path.  
- **Evidence-Ruled-Out Case**: The current path (including extra steps) is suboptimal. The terminal outcome shows the task failed despite completing `source_rows` and other steps, suggesting that **additional processing beyond `expand_store` may not be required** for publication. However, this remains unconfirmed due to the failed submission.

**Alternative Explanations**:  
The failure to publish could stem from missing prerequisites (e.g., incomplete indexing or dictionary attachment) or from the system rejecting `source_rows` as insufficient for the deliverable. The trajectory does not clarify whether `source_rows` alone meets the target or if further mapping/aggregation is mandatory. Future tasks should test whether publishing after `expand_store` alone achieves success.
</trajectory_skill>