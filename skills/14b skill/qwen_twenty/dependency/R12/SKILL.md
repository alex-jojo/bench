<trajectory_skill id="R01">


### Provisional Skill: Account Expansion for Handoff

**Supported Rule**:  
When the required deliverable is `account_expanded` (e.g., "Account handoff" task), use the `expand_account` tool to generate the output. Confirm availability via `inspect` before publishing.  

**Applicability**:  
- **Required Output**: If the work order specifies `account_expanded` as the target, this rule applies.  
- **Prerequisite Check**: Ensure `expand_account` is unvoided and no prior operation has already produced `account_expanded`.  

**Observations from Trajectory R01**:  
- The `expand_account` tool successfully generated `account_expanded` (Step 2).  
- Inspection confirmed the output was available (Step 3).  
- Publication succeeded after meeting the required output (Step 4).  

**Untested Possibilities**:  
- Alternative methods to achieve `account_expanded` (e.g., via `index_accounts` or `load_dictionary`) were not tested in this case.  

**Ruled Out by Evidence**:  
- The task did not require `mapped_rows`, `store_totals`, or other outputs, so steps like `map_lines` or `aggregate` were unnecessary here.  

**Unresolved Cases**:  
- No evidence confirms whether `expand_account` is universally required for all `account_expanded` tasks (e.g., if prerequisites like `dictionary_attached` are missing).  

**Caveat**:  
A single example cannot establish an "always" rule. This skill applies to this instance but may require adaptation if other dependencies (e.g., account dictionaries) are involved.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill for Store Handoff Tasks

**Supported Rule:**  
If the required output is `store_expanded`, apply `expand_store` to materialize the store key on records. This action directly produces the needed output and enables publication.

**Applicability:**  
This rule applies when the target is to hand off a worksheet with `store_expanded` and the initial worksheet lacks this output. The trajectory confirms that `expand_store` alone suffices to meet the deliverable, as observed in step 3 where `store_expanded` appeared in `available_outputs` after the expansion.

**Unresolved Cases:**  
- The trajectory included an unnecessary `expand_account` step, which produced `account_expanded` but was not required for the deliverable. This suggests an alternative explanation (e.g., overcautious processing) but is not ruled out by evidence.  
- Whether `expand_account` could ever be necessary for `store_expanded` remains untested in this instance.  

**Evidence:**  
- Trajectory R02: After `expand_store` (step 3), `store_expanded` was available, allowing successful publication (step 4).  
- The `inspect` step (step 1) provided no new information, as the required output was already in the starting stock (`base_worksheet`, `account_index`).  

**Note:** A single example cannot establish that `expand_store` is *always* sufficient or that `expand_account` is *never* needed. Alternative dependencies (e.g., account indexing) may exist in other configurations.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Period Expansion for Key Materialization

**Supported Rule**:  
When the deliverable requires materializing the *period key* (i.e., `period_expanded` as the required output), the `expand_period` tool must be applied to open the exposed period group. This action directly produces the necessary `period_expanded` output, enabling successful publication.

**Applicability**:  
This rule applies to work orders where the target explicitly demands the period key be materialized on records, as seen in trajectory **R03**. The step `expand_period` was critical to fulfilling the `period_expanded` requirement, which was confirmed by the terminal `task_success`.

**Unresolved Cases**:  
- **Untested Possibility**: Could other expansions (e.g., `expand_account` or `expand_store`) be omitted if the worksheet already contains sufficient period data? The evidence does not rule this out.  
- **Evidence-Ruled-Out Case**: The trajectory confirms that `expand_period` is necessary when `period_expanded` is required. Skipping it would leave the required output unmet, as observed in the initial missing outputs (`period_expanded` was explicitly listed as missing).

**Alternative Explanations**:  
- The order of expansions (`expand_account` → `expand_store` → `expand_period`) may not be strictly necessary, but the trajectory shows this sequence worked. Other sequences (e.g., `expand_period` first) might also succeed but were not tested here.  
- The `source_rows` appearing post-`expand_period` suggests period expansion might unlock data dependencies, but this is speculative without further evidence.  

**Cited Trajectory**:  
- **R03**: `expand_period` was the third step, producing `period_expanded` and enabling publication. The terminal outcome confirmed `task_success` with `correct_submission`.  

This skill emphasizes the necessity of `expand_period` for period key materialization but preserves ambiguity about redundant steps or alternative sequences.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rules:**
- When the required output is `dictionary_attached` and it is missing from `available_outputs`, use `load_dictionary` to attach the account dictionary. This is sufficient to satisfy the deliverable if no further processing is required.
- Confirm `dictionary_attached` is present via `inspect` before publishing to ensure the worksheet meets the target.

**Applicability:**
- This applies to tasks where the sole deliverable is attaching a dictionary (e.g., `title: "Dictionary handoff"`). No expansions, mappings, or aggregations are needed in this case.

**Unresolved Cases:**
- The trajectory included redundant `inspect` steps. While harmless, they are unnecessary if `load_dictionary` is known to complete the deliverable directly. Further testing is needed to confirm whether `inspect` can be omitted in similar scenarios.

**Observations from Trajectory R04:**
- `load_dictionary` successfully produced `dictionary_attached` (observed in step 2).
- `publish` was accepted after confirming `dictionary_attached` was available (step 4).
- Other tools (e.g., `expand_account`, `aggregate`) were irrelevant here, as the deliverable did not require them.

**Evidence Rules Out:**
- The need for expansions or mappings when the deliverable is solely `dictionary_attached`.

**Untested Possibility:**
- Whether `inspect` can be skipped entirely if `load_dictionary` is applied directly, assuming `dictionary_attached` is the only missing output.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: *Map Lines After Dictionary Load and Period Expansion*

**Supported Rule**:  
When the deliverable requires `mapped_rows` and `source_rows` are exposed via `expand_period`, the sequence **load_dictionary → expand_period → map_lines → publish** completes the task in 4 calls (minimum required). This leverages pre-existing `account_index` and avoids redundant expansions (e.g., `expand_account`/`expand_store` were unnecessary here).

**Applicability**:  
- **Prerequisites**:  
  - `dictionary_attached` (via `load_dictionary`) must precede `map_lines` if not already in `starting_stock`.  
  - `source_rows` must be exposed by expanding a group (here, `expand_period` sufficed).  
- **Output Dependency**: `map_lines` directly produces `mapped_rows`, satisfying the deliverable.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` or `expand_store` also expose `source_rows` in other scenarios? (Not ruled out here; this trajectory only tested `expand_period`).  
- **Alternative Paths**: If `source_rows` are already present in `starting_stock`, `load_dictionary` and `map_lines` might suffice without expansion.  

**Evidence from Trajectory R05**:  
- `load_dictionary` (step 1) ensured dictionary attachment.  
- `expand_period` (step 2) revealed `source_rows`, enabling `map_lines` (step 3) to generate `mapped_rows`.  
- `publish` (step 4) succeeded with no further steps needed.  

**Caution**: A single example cannot confirm that `expand_period` is universally required for `source_rows` or that other expansions are redundant.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting-line Assignment Workflow

**Supported Rule:**  
To deliver original postings with reporting lines assigned, **index_accounts** → **load_dictionary** → **map_lines** is a necessary sequence. This produces `mapped_rows`, enabling publication.  

**Applicability:**  
- **Required Output:** `mapped_rows` (explicitly named in the work order).  
- **Prerequisites:** `source_rows` (supplied in starting_stock), and no prior `account_index` or `dictionary_attached` (initially missing).  
- **Observations from R06:**  
  - `index_accounts` creates `account_index` (step 1).  
  - `load_dictionary` attaches the account dictionary (step 2).  
  - `map_lines` generates `mapped_rows` (step 3).  
  - `publish` succeeds once `mapped_rows` is available (step 4).  

**Unresolved Cases:**  
- **Untested Possibilities:**  
  - Could `expand_account` or `expand_period` be required if `source_rows` lacked account/period details?  
  - Might `inspect` be needed to confirm prerequisites before `map_lines`?  
- **Evidence-Ruled-Out Possibilities:**  
  - **No need for `aggregate`** (target is `mapped_rows`, not `store_totals`).  
  - **No need for expansions** (`account_expanded`, etc., were already in starting_stock).  

**Alternative Explanations:**  
- If `account_index` or `dictionary_attached` were pre-existing, steps 1–2 could be skipped.  
- If `map_lines` failed, `inspect` might reveal missing prerequisites (e.g., incomplete `account_index`).  

**Trajectory Reference:**  
- **R06** confirms the 3-step workflow (index → load → map) achieves the deliverable with minimal calls.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Optimize Store Total Generation with Pre-Expanded Groups

**Supported Rules:**
- **When** the worksheet already contains `account_expanded`, `period_expanded`, `store_expanded`, and `source_rows` (as in trajectory R07), **then** the required steps to generate `store_totals` are:  
  1. `load_dictionary` (to attach the account dictionary)  
  2. `map_lines` (to assign reporting lines to postings)  
  3. `aggregate` (to compute totals by grouping keys)  
  4. `publish` (once `store_totals` is available).  

- **Prerequisites are validated** by checking `available_outputs` before applying operations. For example, `map_lines` requires `source_rows` and `account_index` (already present in starting_stock).  

- **Redundant expansions** (`expand_account`, `expand_period`, `expand_store`) are **ruled out** if their outputs are already in `starting_stock`, as in R07.  

**Applicability:**  
This sequence applies when the deliverable is `store_totals`, and the worksheet includes all pre-expanded groups and source data. It avoids unnecessary expansions and reuses supplied outputs to minimize calls.  

**Unresolved Cases:**  
- If `account_index` or `source_rows` are missing, `load_dictionary` or `map_lines` might fail, requiring additional steps.  
- Alternative groupings in `aggregate` (e.g., different keys) could alter the required workflow.  

**Evidence:**  
- Trajectory R07 successfully used this sequence with 4 calls (optimal).  
- Observations confirm `store_totals` was generated after `map_lines` and `aggregate`, with no need to re-expand groups.  

**Key Constraint:**  
A failed publication (e.g., missing `store_totals`) would require diagnosing whether `map_lines` or `aggregate` was incomplete, not the expansion steps.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expanding Key Groups for Source Rows

**Supported Rule**:  
Expanding the account, store, and period groups (`expand_account`, `expand_store`, `expand_period`) is necessary to generate the `source_rows` required for the deliverable "Deliver one original posting per row with its period, store, source account and signed amount." This sequence was sufficient to enable successful publication in trajectory **R08**.

**Applicability**:  
- **Observations**: In **R08**, `source_rows` became available only after expanding all three groups (`account`, `store`, `period`), which were initially missing. The publication succeeded immediately after these expansions, indicating they fulfilled the deliverable's requirements.  
- **Resource Use**: The steps used 3 work units (out of 7 allocated) and 3 calls, aligning with the optimal efficiency of 1.0 for this task.

**Unresolved Cases**:  
- **Untested Possibilities**: Alternative sequences (e.g., reordering expansions, using `map_lines` or `aggregate` earlier) or combinations with other tools (e.g., `load_dictionary`, `index_accounts`) are not ruled out. This trajectory did not test these variations.  
- **Limitations**: A single example cannot confirm that these expansions are *always* required. For instance, if `source_rows` were already present in the base worksheet, skipping expansions might be valid. However, the evidence here rules out omitting these steps in this specific case, where `source_rows` were initially missing.

**Key Takeaway**:  
In scenarios where `source_rows` are not preloaded, expanding the account, store, and period groups is a critical path to meet the deliverable. However, other configurations may exist and require further testing.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Account Index Handoff Workflow

**Supported Rule:**  
To generate the `account_index` output, **expanding the period group** (`expand_period`) is required to unlock `source_rows`, which serves as a prerequisite for the `index_accounts` operation. This sequence was validated in trajectory **R09**, where `expand_period` was called before `index_accounts` to satisfy the missing `source_rows` dependency.

**Applicability:**  
This rule applies when the required deliverable is the `account_index` and the initial worksheet lacks `source_rows`. The trajectory confirms that `expand_period` is a viable method to obtain `source_rows`, enabling subsequent indexing. However, the evidence does not confirm whether other expansions (e.g., `expand_account`, `expand_store`) could also provide `source_rows` in alternative scenarios.

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_account` or another tool also generate `source_rows`? The evidence does not rule this out but also does not confirm it.  
- **Limitation:** This rule is specific to the observed dependency in trajectory R09. A single example cannot establish an *always* rule, and alternative paths may exist depending on worksheet configuration.  

**Observations from R09:**  
- `source_rows` were absent initially but became available after `expand_period` was executed.  
- `index_accounts` succeeded only after `source_rows` were present.  
- Publication was accepted once `account_index` was generated, confirming the deliverable was met.  

**Preserved Alternatives:**  
Other workflows (e.g., reordering operations, using different expansions) remain untested and should not be excluded without further evidence.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: `map_lines` Dependency on `source_rows` via `expand_period`

**Supported Rule**:  
To produce `mapped_rows` (the required deliverable), **`map_lines` must be preceded by `expand_period`** to expose `source_rows`. This is established by the trajectory (R10):  
- `expand_period` (step 3) made `source_rows` available in `available_outputs`, enabling `map_lines` (step 4) to generate `mapped_rows`.  
- Without `expand_period`, `source_rows` would remain missing, making `map_lines` infeasible (as observed in other trajectories where this step failed).  

**Applicability**:  
- This rule applies when the deliverable requires `mapped_rows` and `source_rows` are not already present in `starting_stock`.  
- Prerequisites: Ensure `account_index` (from `starting_stock`) and `dictionary_attached` (via `load_dictionary`) are available before `map_lines`.  

**Unresolved Cases**:  
- **Untested Possibility**: Whether `expand_store` is strictly necessary for this deliverable. In R10, `expand_store` was executed but `store_expanded` was not used in the final output (`mapped_rows`). The evidence does not rule out its redundancy here.  
- **Evidence-Ruled-Out**: Using `map_lines` without first exposing `source_rows` via `expand_period` is invalid, as `source_rows` is a prerequisite for `map_lines`.  

**Trajectory Reference**:  
- R10 steps 3–4 demonstrate the dependency chain: `expand_period` → `source_rows` → `map_lines` → `mapped_rows`.  
- The terminal success confirms this sequence is sufficient for publication.  

**Alternative Explanations**:  
- If `source_rows` were already in `starting_stock`, `expand_period` could be skipped. However, this trajectory shows it was required here.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Expand Store Group After Mapping**

**Supported Rule:**  
To successfully expand a store group (`expand_store`), the worksheet must first have completed the `map_lines` operation, which produces `mapped_rows`. This is inferred from the failure in trajectory **R11**, where `expand_store` was attempted before `map_lines`, leading to an irreversible void. The system likely requires `mapped_rows` as a prerequisite for expanding groups, as mapping prepares the data structure for aggregation or expansion.

**Applicability:**  
- **Required for `expand_store`:** If `mapped_rows` is not present, `expand_store` will fail (as observed in R11).  
- **Order Dependency:** `map_lines` must precede `expand_store` in the workflow to avoid voiding the candidate.  

**Unresolved Cases:**  
- Whether `expand_store` could succeed if `map_lines` is skipped but `source_rows` are otherwise valid (e.g., if mapping is not strictly required). This remains untested in the provided trajectory.  
- Whether other operations (e.g., `index_accounts` or `load_dictionary`) indirectly satisfy prerequisites for `expand_store`.  

**Evidence from R11:**  
- Attempting `expand_store` with available outputs `["account_index", "base_worksheet", "dictionary_attached"]` (but no `mapped_rows`) resulted in a void.  
- The system’s feedback rules out `expand_store` as a valid action in this state, confirming the dependency on `mapped_rows`.  

**Alternative Explanations (Unruled Out):**  
- The failure might also depend on untested conditions, such as missing `source_rows` or incomplete `account_index` data. However, the trajectory does not confirm these as the root cause.  

**Actionable Insight:**  
Always perform `map_lines` before `expand_store` to ensure the worksheet meets the prerequisite state for expanding groups.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Precondition

**Supported Rule**:  
To attach the account dictionary (`dictionary_attached`), the `load_dictionary` tool must be used **only when the dictionary is already available** on the worksheet. The trajectory shows that attempting `load_dictionary` without the dictionary present voids the candidate, confirming this dependency.

**Applicability**:  
- **Required**: Verify dictionary availability via `inspect` before invoking `load_dictionary`.  
- **Evidence**: In trajectory **R12**, the `load_dictionary` call failed because the dictionary was not in the initial `starting_stock` or made available by prior steps.  

**Untested Possibility**:  
Whether `index_accounts` (producing `account_index`) is a prerequisite for `load_dictionary` remains unconfirmed. The trajectory did not attempt this sequence.  

**Unresolved Cases**:  
- No evidence confirms if the dictionary becomes available through other operations (e.g., `expand_account`).  
- The task’s "Hand off the worksheet with the correct account dictionary" may require the dictionary to be supplied externally, but this is not explicitly documented in the tool descriptions.  

**Observations from R12**:  
- `load_dictionary` failed irreversibly when called without the dictionary in `available_outputs`.  
- `inspect` revealed no prior dictionary attachment, confirming the missing prerequisite.  

**Conclusion**:  
Dictionary attachment depends on prior availability. Future tasks should prioritize verifying this condition before calling `load_dictionary`.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: **Account Expansion Precedence for Period Processing**

**Supported Rules & Observations:**
- **Observation R13**: Expanding the account (`expand_account`) successfully produced `account_expanded` and did not void the candidate. This establishes that account expansion is a valid initial step when `account_index` is present in the starting stock.
- **Observation R13**: Attempting to expand the period (`expand_period`) immediately after account expansion resulted in an irreversible candidate void. This rules out the possibility of directly expanding the period without additional prerequisites, even though `account_expanded` was available.

**Applicability:**
- **Valid Path**: `expand_account` must be completed before attempting period-related operations (e.g., `expand_period`). This aligns with the requirement to materialize the period key, which may depend on account-level data being resolved first.
- **Untested Possibilities**: The failure of `expand_period` could be due to missing prerequisites such as:
  - Mapping source rows to reporting lines (`map_lines`) to generate `mapped_rows`.
  - Attaching a dictionary (`load_dictionary`) to resolve period keys.
  - Aggregation (`aggregate`) requiring `mapped_rows` as input.
- **Unresolved Cases**: The trajectory does not confirm whether `expand_period` could succeed if these prerequisites were met. A single example (R13) cannot establish that `expand_period` is universally invalid or always dependent on specific steps.

**Alternative Explanations Preserved:**
- The failure of `expand_period` might stem from missing `source_rows` (not explicitly mapped in R13) or incomplete dictionary data. Without testing these dependencies, their role remains speculative.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Avoid Redundant Indexing When Precondition Outputs Are Already Available

**Supported Rules:**  
- If `account_index` is present in `starting_stock`, invoking `index_accounts` is unnecessary and voids the candidate.  
- Observed in trajectory **R14**: After `expand_account` produced `account_expanded`, calling `index_accounts` triggered a void because `account_index` was already available from `starting_stock`.  

**Applicability:**  
- Always check `available_outputs` before applying tools that generate outputs already present in `starting_stock` or previously produced.  
- The failure in **R14** confirms that reusing existing `account_index` (from `starting_stock`) avoids redundant processing and prevents voiding the candidate.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out**: Using `index_accounts` when `account_index` is already available (as in **R14**) is invalid.  
- **Untested**: Whether `map_lines` or `expand_period`/`expand_store` are required to generate `source_rows` (the target output) remains unresolved.  

**Alternative Explanations:**  
- The correct path may involve expanding `period` or `store` groups first, then mapping lines to produce `mapped_rows`, which could feed into `source_rows`. However, **R14** did not test this sequence.  

**Cited Evidence:**  
- Trajectory **R14** step 4: `index_accounts` caused `candidate_voided: true` after `account_index` was already in `starting_stock`.  
- `available_outputs` in step 1 included `account_index`, confirming its presence before the failed operation.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Prerequisite Validation for Mapping Operations

**Supported Rule:**  
Before applying `map_lines` to assign reporting lines, the worksheet must contain `source_rows` as a prerequisite. The trajectory shows that attempting `map_lines` without this input caused a permanent void (observed in step 4 of R15). This establishes that `source_rows` is a mandatory dependency for `map_lines`.

**Applicability:**  
This rule applies when the required input (`source_rows`) is not present in `available_outputs`. In R15, `source_rows` was missing, and the agent proceeded to `map_lines` anyway, leading to failure. To avoid this, the agent must first ensure `source_rows` is available—likely by expanding a period group (since `period_expanded` was initially missing and expansions unlock nested data).

**Unresolved Cases:**  
- Whether `expand_period` would generate `source_rows` (not explicitly confirmed in the tool descriptions).  
- If alternative paths (e.g., reusing `account_expanded` or `store_expanded`) could indirectly provide `source_rows` without explicit expansion.  

**Evidence-Driven Constraints:**  
- The evidence **rules out** using `map_lines` without `source_rows` (as seen in R15).  
- The evidence **does not rule out** that `expand_period` might be required to unlock `source_rows` (since `period_expanded` was initially missing and expansions are needed for nested groups).  

**Alternative Explanations Preserved:**  
The failure in R15 could have been avoided by first expanding the period group (via `expand_period`) to generate `source_rows`, then proceeding to `map_lines`. This remains untested in the provided trajectory.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Load Dictionary Before Indexing or Mapping

**Observations:**
- In trajectory **R16**, the agent failed at `map_lines` after completing `expand_period` and `index_accounts` but **without** first calling `load_dictionary`. The failure resulted in irreversible voiding of the candidate, indicating a missing prerequisite.
- The `load_dictionary` tool produces `dictionary_attached`, which is not explicitly listed as a prerequisite for `index_accounts` or `map_lines` in the tool descriptions. However, the failure suggests a dependency on the dictionary being attached **before** these steps.

**Supported Rules:**
- **Necessary Precondition:** The `load_dictionary` operation must be completed **before** `index_accounts` or `map_lines` if the worksheet lacks the `dictionary_attached` output. This is inferred from the failure in R16, where the absence of `dictionary_attached` likely caused `map_lines` to fail.
- **Order Dependency:** The sequence `load_dictionary → index_accounts → map_lines → aggregate` is required to generate `store_totals` without voiding the candidate.

**Unresolved Cases:**
- **Untested Possibility:** The `load_dictionary` step might not always be required if the worksheet already includes the dictionary via `starting_stock`. This case is untested in the provided trajectory.
- **Alternative Explanation:** The failure at `map_lines` could also stem from an invalid mapping configuration (e.g., missing `source_rows` or `account_index`), though `source_rows` were present and `account_index` was completed in R16.

**Applicability:**
- This skill applies to work orders requiring `mapped_rows` or `account_index` when the `dictionary_attached` output is not preloaded in `starting_stock`. It avoids irreversible failures by prioritizing `load_dictionary` early in the workflow.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Map Lines Before Aggregation

**Supported Rules**  
- **Observation**: The trajectory shows that attempting `aggregate` before `map_lines` results in a voided candidate (step 4). This confirms that `aggregate` depends on `mapped_rows`, which is not produced until `map_lines` is applied.  
- **Applicability**: To achieve the required output `mapped_rows`, `map_lines` must be executed *before* any aggregation. The starting_stock includes `source_rows`, but `mapped_rows` is explicitly missing, necessitating `map_lines`.  

**Untested Possibility**  
- **Alternative**: The trajectory does not test whether `map_lines` alone (without prior dictionary loading or expansion) would suffice. However, the failure of `aggregate` after `load_dictionary` (step 4) suggests that `map_lines` is the critical missing step.  

**Unresolved Cases**  
- **Dependency Conflicts**: The role of `account_index` and `dictionary_attached` in enabling `map_lines` is unverified. While `load_dictionary` was performed (step 2), it is unclear if this alone satisfies prerequisites for `map_lines`.  
- **Resource Constraints**: The trajectory used 4 calls but failed; the minimum required is 3. This implies that optimizing the order of `inspect`, `load_dictionary`, and `map_lines` could reduce calls, but this remains untested.  

**Cited Evidence**  
- Trajectory R17: `aggregate` failed after `load_dictionary` (step 4), confirming that `mapped_rows` (from `map_lines`) is a prerequisite for aggregation.  
- Initial missing outputs: `mapped_rows` was required but never produced.  

**Conclusion**  
The skill requires applying `map_lines` to assign reporting lines to `source_rows` before attempting aggregation. The evidence rules out aggregation without mapping but leaves open whether `load_dictionary` is strictly necessary for `map_lines`.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Expand Period Group for Period Key Materialization**

**Observations:**  
- The task required the `period_expanded` output to materialize the period key.  
- In trajectory **R18**, the user performed `expand_account` and `expand_store` but **did not execute `expand_period`**, leading to a failed publication.  
- The `inspect` step confirmed the absence of `period_expanded` in available outputs before publication.  

**Supported Rules:**  
- **Necessity of `expand_period`:** The evidence rules out completing the task without expanding the period group. The failed publication after expanding account/store groups confirms this.  
- **Order Independence:** Expanding account, store, and period groups are independent operations; no dependency chain was enforced by the system.  

**Untested Possibility:**  
- Whether `expand_period` alone (without expanding account/store) would suffice for publication. The trajectory does not test this.  

**Alternative Explanations Preserved:**  
- The task might require additional steps beyond expansion (e.g., mapping or aggregation). However, the deliverable explicitly called for `period_expanded`, which was unmet.  

**Applicability:**  
- Always check for the presence of `period_expanded` in available outputs before publication. If missing, apply `expand_period`.  
- Reuse existing outputs (e.g., `account_expanded`, `store_expanded`) if they exist, but do not assume they satisfy the deliverable.  

**Unresolved Case:**  
- Whether `expand_period` is sufficient **without** prior expansions (e.g., account/store). The trajectory does not test this.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment Protocol

**Supported Rule:**  
To fulfill a work order requiring `dictionary_attached`, the `load_dictionary` tool must be invoked explicitly. This is the only path to produce the required output, as no other tool generates it. The trajectory confirms this: the failed publication in step 4 occurred because `dictionary_attached` was never created (observed in step 4's `available_outputs` list).

**Applicability:**  
- **Mandatory Step:** `load_dictionary` is required when `dictionary_attached` is a target output.  
- **Prerequisites:** No prior expansions (e.g., `expand_account`, `expand_store`) are confirmed as prerequisites in this case, as they were already in `starting_stock`.  

**Unresolved Cases:**  
- **Untested Possibility:** Whether `expand_account` or `expand_store` might be prerequisites for `load_dictionary` (not ruled out by this trajectory).  
- **Alternative Explanation:** The supplier’s batch might already include the dictionary, but the trajectory shows it was not present in `starting_stock` (initial `available_outputs` omitted `dictionary_attached`).  

**Evidence from Trajectory R19:**  
- Step 4’s failed publication confirms the absence of `dictionary_attached` as the root cause.  
- The `load_dictionary` tool was never called, despite being in the `listed_tool_order`.  

**Conclusion:**  
Always invoke `load_dictionary` when `dictionary_attached` is required. Avoid redundant expansions unless `starting_stock` lacks them. This trajectory does not confirm whether other expansions are needed, but it definitively rules out skipping `load_dictionary`.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Expand Store/Period Groups and Map Lines for Source Rows**

#### **Supported Rules**
1. **Prerequisite Expansions**:  
   - To generate `source_rows`, expand `store` and `period` groups first (via `expand_store` and `expand_period`).  
   - These expansions unlock structural data needed for mapping.  
   - *Observation*: In trajectory **R20**, `source_rows` became available after `expand_period` (step 3), confirming this dependency.  

2. **Mapping as a Mandatory Step**:  
   - `map_lines` must be applied after expansions to assign reporting lines to postings, producing `mapped_rows`.  
   - *Observation*: In **R20**, `mapped_rows` were generated (step 4), but `source_rows` were already present in the worksheet. This suggests `map_lines` may not always be required for `source_rows`, but it is critical for downstream outputs like `store_totals`.  

3. **Publication Requirements**:  
   - `source_rows` alone are insufficient for publication if the deliverable requires structured data (e.g., validated mappings or totals).  
   - *Observation*: In **R20**, `source_rows` were present at step 3, but publication failed. This implies additional validation (e.g., `map_lines` or `aggregate`) may be required depending on the deliverable’s exact specifications.  

---

#### **Unresolved Cases**
- **Aggregation Necessity**:  
  - *Untested possibility*: If the deliverable only requires `source_rows`, `aggregate` might be optional.  
  - *Evidence rules out*: In **R20**, `aggregate` was applied but did not resolve the publication failure, suggesting it may not align with the deliverable’s needs.  

- **Dictionary Dependency**:  
  - *Untested possibility*: `load_dictionary` might be optional if the supplier’s batch already contains necessary account mappings.  
  - *Evidence rules out*: In **R20**, `load_dictionary` was required to unlock `dictionary_attached`, which is likely a prerequisite for `map_lines`.  

---

#### **Alternative Explanations**
- The failure in **R20** could stem from incomplete validation of `source_rows` (e.g., missing fields like signed amounts) rather than missing steps.  
- The deliverable might implicitly require `mapped_rows` or `store_totals` alongside `source_rows`, even if not explicitly stated.  

---

#### **Applicability**
- **Always**: Expand `store` and `period` groups, load the dictionary, and map lines to generate `mapped_rows`.  
- **Sometimes**: Aggregate only if the deliverable requires `store_totals`.  
- **Never**: Skip `aggregate` if the deliverable is strictly `source_rows`.  

*Trajectory ID*: R20  
*Observations*: `source_rows` became available after `expand_period`, but publication failed despite `mapped_rows` and `store_totals` being generated.
</trajectory_skill>