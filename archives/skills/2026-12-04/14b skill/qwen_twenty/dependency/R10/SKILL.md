<trajectory_skill id="R01">


### Provisional Skill: Store Expansion for Key Materialization

**Supported Rule**:  
If the required output is `store_expanded` (e.g., to materialize the store key), applying `expand_store` directly on the worksheet suffices to meet the deliverable. This was confirmed in trajectory **R01**, where `expand_store` produced the needed output, allowing successful publication without additional steps.

**Applicability**:  
- **Observations**: In R01, `expand_store` generated `store_expanded` (available_outputs after Step 2), which satisfied the work order’s target. The publication succeeded with no further processing required.  
- **Resource Efficiency**: This approach used 2 calls (inspect + expand_store + publish) but the trajectory used 4 calls. However, the optimal minimum was 2, suggesting redundant steps (e.g., the second inspect) could be omitted.  

**Unresolved Cases**:  
- **Untested Possibilities**: Could other operations (e.g., `map_lines` or `aggregate`) also generate `store_expanded`? The evidence does not rule this out.  
- **Dependencies**: The trajectory did not test whether `expand_store` requires prerequisites (e.g., `source_rows` or `dictionary_attached`). These might be implicitly satisfied by the base worksheet.  

**Alternative Explanations**:  
- The success might depend on the base worksheet already containing ungrouped store data, making expansion trivial. Other trajectories with different starting_stock might require additional steps (e.g., `load_dictionary` or `index_accounts`).  

**Caveat**:  
A single example cannot establish an "always" rule. This skill applies to cases where `store_expanded` is the sole required output and the base worksheet supports direct expansion.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Period Expansion for Handoff

**Supported Rules:**
- To fulfill a work order requiring `period_expanded`, use the `expand_period` tool after ensuring prerequisites are met (e.g., worksheet structure allows expansion).
- Reuse existing outputs (e.g., `dictionary_attached` is already available and does not require `load_dictionary`).

**Applicability:**
- Trajectory **R02** demonstrates that `expand_period` successfully produces `period_expanded`, meeting the deliverable. The `inspect` step confirmed initial state, and `publish` finalized the order after expansion.
- The `expand_store` step (step 2) was unnecessary for this task, as `store_expanded` was not a required output. This added an extra call, reducing efficiency.

**Unresolved Cases:**
- **Untested Possibility:** Could `expand_period` be applied directly without prior `expand_store`? The evidence does not rule this out, as the worksheet’s structure (e.g., nested groups) might allow independent expansion. However, the example shows `expand_store` was used first, suggesting potential dependencies not explicitly documented.
- **Evidence-Ruled-Out:** The `load_dictionary` tool was not needed, as `dictionary_attached` was already in `starting_stock`. Attempting it would void the candidate.

**Alternative Explanations:**
- The `expand_store` step might have been a misstep due to confusion over worksheet structure. Future tasks should prioritize only required outputs (e.g., `period_expanded`) and avoid redundant expansions.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Account Expansion for Handoff

**Supported Rule**:  
When the required output is `account_expanded` (as in the "Account handoff" task), expanding the account group via `expand_account` is sufficient to materialize source account codes on the worksheet. This action directly produces the required output, enabling successful publication.

**Applicability**:  
This rule applies when the target is to expose account-level data (e.g., materializing source account codes) and the required output explicitly names `account_expanded`. The trajectory confirms that no prior steps (e.g., `load_dictionary`, `map_lines`) were needed for this specific task, as the `expand_account` action alone fulfilled the deliverable.

**Unresolved Cases**:  
- **Untested Possibility**: If the worksheet required additional transformations (e.g., mapping or indexing) before account expansion, this rule might not apply.  
- **Evidence-Ruled-Out Case**: The need for `index_accounts` or `map_lines` was not triggered here, as the task did not require linking accounts to external keys or assigning reporting lines.  

**Observations from Trajectory R03**:  
- After `expand_account` (step 3), `account_expanded` appeared in `available_outputs`, satisfying the task's required output.  
- Publication succeeded immediately afterward (step 4), confirming that the deliverable was met.  

**Alternative Explanations**:  
Other expansions (e.g., `expand_store`, `expand_period`) might be prerequisites in different contexts, but this instance shows they are not strictly required for `account_expanded` alone.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Index Accounts for Batch Index Delivery

**Supported Rule**:  
When the required deliverable is the `account_index` (linking source accounts to supplier record keys), applying the `index_accounts` tool directly generates the necessary output. This bypasses expansion steps (e.g., `expand_account`, `expand_store`) and mapping steps (`map_lines`), as observed in trajectory **R04**. The `index_accounts` operation was sufficient to populate `account_index` and enable publication.

**Applicability**:  
This rule applies when:  
- The target is to deliver `account_index`.  
- The `dictionary_attached` and `base_worksheet` are already present in `starting_stock` (as in R04).  
- No intermediate expansion or mapping is explicitly required by the work order.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `index_accounts` fail if prerequisites (e.g., `dictionary_attached`) are missing? Not ruled out here.  
- **Evidence-Ruled-Out Possibility**: Expansion steps (`expand_account`, etc.) or mapping (`map_lines`) are unnecessary for this specific deliverable, as their omission did not prevent success in R04.  

**Trajectory Evidence**:  
- In R04, `index_accounts` was called once (Step 2), producing `account_index` (available in Step 3).  
- Publication succeeded immediately after (Step 4), confirming the deliverable was met.  

**Note**: A single example cannot establish universal rules. Alternative paths (e.g., involving expansions) may exist but were not tested here.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Index-Accounts → Expand-Account → Map-Lines → Publish

**Supported Rules**:  
- To deliver `mapped_rows`, first index accounts (`index_accounts`) to link source accounts to supplier keys. This creates `account_index`, a prerequisite for expanding account groups (`expand_account`).  
- After expanding the account group (`account_expanded`), apply `map_lines` to assign reporting lines to source postings, producing `mapped_rows`.  
- Publication (`publish`) succeeds only when `mapped_rows` is present and no unmet prerequisites exist.  

**Applicability**:  
- This sequence is valid for work orders requiring `mapped_rows` as the deliverable, with `account_expanded` and `account_index` available in starting stock.  
- Trajectory **R05** confirms this workflow completes the task in 4 optimal calls, using 3 work units.  

**Unresolved Cases**:  
- Untested: Whether `expand_account` could bypass `index_accounts` if `account_index` were already present (e.g., from a supplier step).  
- Evidence rules out: Using `aggregate` or `expand_period` here, as they produce unrelated outputs (`store_totals`, `period_expanded`) not required for `mapped_rows`.  

**Observations**:  
- Trajectory R05’s steps [1–4] show `index_accounts` → `expand_account` → `map_lines` → `publish` achieves the goal without voiding the candidate.  
- Intermediate outputs (`account_index`, `account_expanded`, `mapped_rows`) align with the toolchain’s dependencies.  

**Alternative Explanations**:  
- If `account_expanded` were already in starting stock, skipping `index_accounts` might be possible (untested).  
- Other tool orders (e.g., `inspect` first) are not ruled out but unnecessary here due to the direct path to publication.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill:  
**When the required output is `mapped_rows` and `source_rows` are present with pre-expanded groups (`account_expanded`, `period_expanded`, `store_expanded`), prioritize loading the dictionary, indexing accounts, and mapping lines in sequence. Publish immediately after `mapped_rows` is generated.**  

#### Observations from Trajectory R06:  
- **Supported Rules**:  
  - `load_dictionary` → `dictionary_attached` (prerequisite for `index_accounts`).  
  - `index_accounts` → `account_index` (prerequisite for `map_lines`).  
  - `map_lines` → `mapped_rows` (directly fulfills the deliverable).  
  - Redundant expansions (e.g., `expand_account`) were unnecessary because `account_expanded` was already in `starting_stock`.  

- **Untested Possibilities**:  
  - Whether `expand_account`/`expand_period`/`expand_store` could be skipped if their expanded states were not explicitly in `starting_stock` (not tested here).  

- **Evidence-Ruled-Out Cases**:  
  - Reapplying `expand_*` tools after `starting_stock` already contains their outputs would void the candidate (per public instructions).  

#### Limitations:  
This rule applies only when `account_expanded`, `period_expanded`, and `store_expanded` are preloaded. A single example cannot confirm if skipping expansions is universally valid. Alternative explanations (e.g., expansions being implicitly required) remain unresolved.  

#### Trajectory Cited:  
- **R06**: Successfully achieved `mapped_rows` via `load_dictionary` → `index_accounts` → `map_lines` → `publish` without redundant expansions.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Store Close Schedule Processing

**Supported Rule:**  
To deliver `store_totals` for period/store/reporting line totals, **index accounts** (to create `account_index`), **map lines** (to generate `mapped_rows`), then **aggregate** (to produce `store_totals`). Publish once `store_totals` is available. This sequence was confirmed in trajectory **R07** with 4 optimal calls.

**Applicability:**  
- Prerequisites: Starting stock must include `source_rows`, expanded groups (`account_expanded`, `period_expanded`, `store_expanded`), and `dictionary_attached`.  
- Dependencies: `index_accounts` → `map_lines` → `aggregate` → `publish`.  

**Unresolved Cases:**  
- Alternative sequences (e.g., reordering `index_accounts`/`map_lines`) are untested.  
- No evidence confirms whether `expand_*` steps are required if starting stock lacks them.  

**Evidence:**  
- Trajectory **R07** successfully used `index_accounts` (step 1), `map_lines` (step 2), `aggregate` (step 3), and `publish` (step 4).  
- Missing outputs (`account_index`, `mapped_rows`, `store_totals`) were resolved in sequence.  
- The evidence **rules out** skipping any of these steps (as they would void the candidate).  

**Note:** A single example does not prove this is the only valid sequence, but it is a confirmed pathway for this configuration.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expand Account Group for Source Rows

**Supported Rule:**  
Expanding the account group (`expand_account`) is necessary to generate `source_rows` when it is a required deliverable. This step is critical for fulfilling the work order's target of delivering one original posting per row with its associated details.

**Applicability:**  
- **Observations from Trajectory R08:**  
  - After calling `expand_account`, the `source_rows` output became available in the worksheet.  
  - Publishing succeeded immediately afterward, indicating that `source_rows` met the deliverable requirement.  
  - No mapping (`map_lines`) or aggregation (`aggregate`) steps were required, as the required output was achieved via expansion.  

**Unresolved Cases:**  
- **Untested Possibility:** Whether `map_lines` could also generate a compatible output (e.g., `mapped_rows`) that satisfies the deliverable if `source_rows` were unavailable.  
- **Alternative Explanation:** The initial worksheet configuration may have allowed `expand_account` to directly produce `source_rows`, bypassing the need for explicit mapping. This may not generalize to cases where `source_rows` is not pre-linked to account expansions.  

**Evidence-Ruled-Out Cases:**  
- **Redundant Steps:** Using `map_lines` or `aggregate` in this specific instance is unnecessary, as the deliverable was fulfilled without them.  
- **Order Dependency:** Expanding `store` and `period` groups first did not interfere with the success of the workflow, suggesting these steps are optional unless other outputs depend on them.  

**Note:** A single trajectory cannot confirm universal rules (e.g., "always expand account first"). This skill applies to cases where `source_rows` is the required output and the worksheet’s initial state allows `expand_account` to generate it.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment Workflow

**Observed Rule:**  
In this instance, attaching the account dictionary (`dictionary_attached`) required first expanding the account group (`expand_account`) to generate `account_expanded` and `source_rows` before invoking `load_dictionary`. This sequence succeeded in fulfilling the required output for the work order.

**Applicability:**  
- **Established Dependency:** The trajectory shows that `expand_account` was performed prior to `load_dictionary`, and the resulting `source_rows` (from expansion) may have been prerequisites for attaching the dictionary. While the tool description for `load_dictionary` does not explicitly state this dependency, the observed sequence suggests it was necessary here.  
- **Resource Constraints:** The initial `starting_stock` included `period_expanded` and `store_expanded`, but not `account_expanded`. This implies that expanding the account was a missing step required to unlock the data structure needed for dictionary attachment.

**Unresolved Cases:**  
- **Untested Possibility:** Could `load_dictionary` have been called directly without prior `expand_account`? The evidence does not rule this out, as the tool's description does not specify prerequisites. Alternative workflows (e.g., loading the dictionary first) remain plausible in other scenarios.  
- **Alternative Explanations:** The `expand_account` step might have been unrelated to the dictionary task, but coincidentally enabled `source_rows` needed for the dictionary. The trajectory does not confirm this causal link definitively.

**Caveats:**  
- A single example cannot establish a universal rule. This sequence may be specific to this work order's configuration (e.g., missing `account_expanded` in `starting_stock`).  
- Future tasks should test whether `load_dictionary` can bypass `expand_account` if `source_rows` are already available.  

**Trajectory Reference:**  
- **ID:** R09  
- **Key Observations:**  
  - `expand_account` generated `account_expanded` and `source_rows`.  
  - `load_dictionary` produced `dictionary_attached`, which satisfied the work order's target.  
  - Publication succeeded after these steps, confirming their correctness for this case.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**When the target is to assign reporting lines to source accounts (required output: `mapped_rows`), and the starting stock includes `base_worksheet`, `store_expanded`, and `dictionary_attached`, the necessary steps are:**  
1. **Expand the period** (`expand_period`) to unlock period-specific data.  
2. **Index accounts** (`index_accounts`) to link source accounts to supplier records.  
3. **Expand the account group** (`expand_account`) to expose `source_rows` (prerequisite for mapping).  
4. **Map lines** (`map_lines`) to assign reporting lines to postings, producing `mapped_rows`.  
5. **Publish** the worksheet once `mapped_rows` is available.  

---

### Observations & Applicability:  
- **Established dependencies**:  
  - `map_lines` requires `source_rows` (produced by `expand_account`) and `account_index` (produced by `index_accounts`).  
  - `expand_period` and `expand_account` must precede mapping to ensure data is accessible.  
  - `dictionary_attached` (in starting stock) enables account indexing without additional steps.  

- **Efficiency**: The trajectory used 5 optimal calls, reusing `store_expanded` and `dictionary_attached` from starting stock. No redundant operations (e.g., `expand_store` or `aggregate`) were needed.  

---

### Untested vs. Ruled-Out Possibilities:  
- **Untested**: Whether `expand_period` could be deferred until after `expand_account` (order independence not confirmed).  
- **Ruled Out**:  
  - `load_dictionary` was unnecessary (dictionary was already attached).  
  - `aggregate` was irrelevant (target was `mapped_rows`, not `store_totals`).  
  - Expanding groups beyond period/account (e.g., `expand_store`) was unnecessary for this deliverable.  

---

### Notes:  
- A single trajectory cannot confirm universal rules (e.g., "always expand period first").  
- Alternative paths (e.g., reordering expansions) remain plausible but untested here.  
- **Trajectory ID**: `R10` (terminal success with `task_success: true`).
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Period Expansion Prerequisites

**Supported Rule:**  
Attempting to expand the period (`expand_period`) without ensuring the worksheet contains the necessary exposed period group data will void the candidate and end the order. This is evidenced by trajectory **R11**, where `expand_period` failed immediately after `index_accounts`, despite prior steps (`load_dictionary`, `index_accounts`) completing successfully. The observation establishes that the operation was invalid at this stage due to missing prerequisites.

**Applicability:**  
When the required output is `period_expanded`, verify that the period group is exposed and accessible on the worksheet before invoking `expand_period`. The failure in R11 suggests that `expand_period` depends on prior processing steps (e.g., mapping or aggregation) or data availability not yet confirmed by the current trajectory.

**Unresolved Cases & Alternatives:**  
- **Untested Possibility:** The period group might become exposed after other operations (e.g., `map_lines` or `aggregate`) are applied first.  
- **Ruled Out:** Directly applying `expand_period` after `index_accounts` (as in R11) is invalid, as it triggers a void.  
- **Alternative Explanation:** The failure could stem from insufficient work units or an incomplete worksheet state, though the trajectory does not confirm this.  

**Preserved Explanations:**  
The evidence does not confirm whether `expand_period` requires specific outputs (e.g., `mapped_rows`) or if the period group was never exposed in this scenario. Further testing is needed to distinguish between these possibilities.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Dictionary Attachment Precedent for Indexing**

**Supported Rule**:  
To execute `index_accounts`, the `load_dictionary` tool must be applied first to attach the account dictionary. This is evidenced by the failure in trajectory **R12**, where `index_accounts` was invoked without `dictionary_attached` in available outputs, causing irreversible voiding of the candidate. The tool's description implies dependency on a dictionary for mapping accounts to supplier keys.

**Applicability**:  
This rule applies when the required output `account_index` depends on an external dictionary for resolving account codes. The evidence in R12 confirms that omitting `load_dictionary` renders `index_accounts` inoperable.

**Unresolved Cases**:  
- Whether other prerequisites (e.g., `account_expanded` or `source_rows`) are also required for `index_accounts` remains untested.  
- Alternative explanations (e.g., `store_expanded` or `period_expanded` being insufficient) are preserved, as the trajectory does not rule out other dependencies.  

**Observations**:  
- In R12, `index_accounts` failed immediately after `expand_account` (which produced `source_rows`) but before `load_dictionary` was attempted.  
- The terminal state shows `dictionary_attached` was never present in available outputs, confirming the missing prerequisite.  

**Actionable Insight**:  
For future tasks requiring `account_index`, prioritize `load_dictionary` before `index_accounts` to avoid voiding the candidate.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Prerequisite Checks for Expansion Operations

**Supported Rules:**
- **Expansion Dependencies:** Expanding groups (e.g., `expand_account`, `expand_period`, `expand_store`) requires verifying that prerequisite outputs (e.g., `mapped_rows`, `account_index`) are available. The failure of `expand_account` in trajectory **R13** confirms that attempting expansion without required prerequisites voids the candidate.
- **Store Expansion Independence:** `expand_store` succeeded without prior processing, suggesting it may not depend on `mapped_rows` or `account_index` (unlike `expand_account`).

**Applicability:**
- Before applying any expansion tool, inspect available outputs to confirm prerequisites are met. For example, `expand_account` likely requires `account_index` (produced by `index_accounts`) or `mapped_rows` (produced by `map_lines`), which were absent in **R13**.

**Unresolved Cases:**
- Alternative explanations exist for why `expand_account` failed: 
  - **Untested Possibility:** The `dictionary_attached` (a starting stock item) might need to be used with `index_accounts` first to generate `account_index`, which could then enable `expand_account`.
  - **Evidence-Ruled-Out Possibility:** The failure was not due to missing work units or calls (resources were sufficient) but specifically due to missing prerequisites.

**Observations Cited:**
- Trajectory **R13** shows `expand_store` succeeded with only `base_worksheet` and `dictionary_attached` present, while `expand_account` failed despite similar resource availability, indicating distinct dependencies.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: **Avoid applying `load_dictionary` before completing `index_accounts`**

#### Observations:
- In trajectory **R14**, attempting `load_dictionary` after `expand_store` immediately voided the candidate, indicating a missing prerequisite.
- The `load_dictionary` tool requires the account index (produced by `index_accounts`) to be available, as the dictionary mapping depends on indexed accounts.
- The available outputs after `expand_store` included `dictionary_attached` (a supplied input), but not `account_index`, which is necessary for dictionary attachment to be meaningful.

#### Applicability:
- **Untested possibility**: Reordering steps to first complete `index_accounts` (to generate `account_index`) before `load_dictionary` might resolve the failure.
- **Evidence-ruled-out possibility**: Applying `load_dictionary` without `account_index` is invalid, as the system explicitly voided the candidate when this was attempted.

#### Unresolved Cases:
- Alternative paths (e.g., `expand_account` → `index_accounts` → `load_dictionary`) remain untested and could be valid. The failure in R14 does not rule out these sequences.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Account Expansion Precedence for Mapping

**Supported Rule:**  
Before applying `map_lines`, ensure `account_expanded` is available. The trajectory shows that attempting `map_lines` without `account_expanded` (which was in `initially_missing_outputs`) caused irreversible failure. The presence of `account_index` (from `index_accounts`) did not suffice, indicating that `expand_account` must precede `map_lines`.

**Applicability:**  
This rule applies when `map_lines` is required and `account_expanded` is not in `available_outputs`. The failure in trajectory **R15** confirms that `map_lines` depends on `account_expanded`, which was never generated due to the missing expansion step.

**Unresolved Cases:**  
- Whether `account_index` could ever substitute for `account_expanded` in other contexts (not tested here).  
- If `map_lines` could succeed with partial expansions or alternative prerequisites (not ruled out by this case).  

**Observations Cited:**  
- In **R15**, `map_lines` failed with `irreversible_failure: true` after `index_accounts` (which produced `account_index`) but without `account_expanded`.  
- `account_expanded` was in `initially_missing_outputs` and never generated, confirming it was a prerequisite not met.  

**Alternative Explanations Preserved:**  
The failure might also stem from missing `source_rows` (in `initially_missing_outputs`), but the trajectory does not confirm this. Further testing would be needed to isolate whether `account_expanded` or `source_rows` was the critical missing prerequisite.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Index Accounts Before Mapping Lines

**Supported Rules:**
- **Prerequisite Dependency:** The `map_lines` operation requires the `account_index` output, which is produced by `index_accounts`. This is established by the failure in step 4, where `map_lines` caused a `candidate_void` after `dictionary_attached` was loaded but `account_index` was never generated.
- **Observations:** The trajectory shows `source_rows` became available after `expand_account` (step 2), and `dictionary_attached` after `load_dictionary` (step 3). However, the absence of `account_index` in available outputs indicates `index_accounts` was never executed, leading to the failure of `map_lines`.

**Applicability:**
- **Mandatory Order:** `index_accounts` must precede `map_lines` to ensure the account index is built before mapping postings to reporting lines.
- **Resource Constraints:** The work order had 7 work units and 9 calls. The failure occurred at step 4 (call 4), leaving 5 calls unused but highlighting the critical dependency.

**Unresolved Cases:**
- **Alternative Explanations:** While the failure likely stems from missing `index_accounts`, the trajectory does not confirm whether `index_accounts` was intentionally skipped or omitted due to misjudged dependencies. The `inspect` tool (step 1) could have clarified prerequisites but was not used to check for `account_index` explicitly.

**Trajectory Evidence:**
- **R16:** `map_lines` failed after `load_dictionary` (step 3) but without `account_index`, which would have required `index_accounts` (not executed). The `terminal` state confirms the work order was scrapped due to this void. 

**Actionable Insight:** Always verify that `index_accounts` completes before invoking `map_lines` to avoid voiding the candidate. Reordering steps to include `index_accounts` would resolve this dependency.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Index Accounts Before Mapping, Avoid Premature Aggregation**

**Supported Rules & Observations**  
- **Indexing accounts** (`index_accounts`) is required to generate `account_index`, a prerequisite for mapping lines (`map_lines`). This was confirmed in trajectory **R17**, where `index_accounts` succeeded (Step 2), enabling subsequent operations.  
- **Aggregation** (`aggregate`) **must be avoided before mapping**. In R17, attempting `aggregate` immediately after indexing caused a permanent void (Step 4), suggesting aggregation depends on `mapped_rows` (which requires `map_lines`) or other untested prerequisites.  
- **Publication** requires `mapped_rows` (the target output). The failed attempt in R17 did not complete this step, implying mapping must precede publication.  

**Untested Possibilities**  
- Whether `map_lines` alone (without aggregation) satisfies the deliverable. The task requires "reporting-line detail," which may only need `mapped_rows`, not `store_totals` from aggregation.  
- If `aggregate` could succeed after `map_lines` (e.g., for supplementary totals), though this remains untested.  

**Unresolved Cases**  
- The exact dependency graph between `map_lines` and `aggregate` is unclear. A single example (R17) cannot confirm whether aggregation is optional or mandatory.  
- Whether `inspect` could have revealed missing prerequisites (e.g., missing `mapped_rows`) before attempting `aggregate`.  

**Applicability**  
This skill applies to tasks requiring `mapped_rows` as the deliverable. Avoid `aggregate` unless `store_totals` is explicitly required. Always index accounts first, then map lines, and inspect prerequisites before aggregation.  

**Cited Trajectory**: R17 (failed attempt to aggregate before mapping).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Account Expansion Requirement

**Supported Rule**:  
To fulfill the required output `account_expanded` in the "Account handoff" task, the `expand_account` tool must be applied. This is confirmed by the trajectory's failure to complete the task despite using `expand_store` and `expand_period`, which only produced unrelated outputs (`store_expanded`, `period_expanded`). The terminal outcome explicitly states the required output `account_expanded` was unmet, and the publication was rejected.

**Applicability**:  
- The `expand_account` tool is the only operation that directly produces `account_expanded` (per tool descriptions).  
- The trajectory's steps (R18) demonstrate that expanding non-account groups (store, period) does not satisfy the target output.  
- The initial missing outputs included `account_expanded`, which was never addressed in the steps taken.

**Unresolved Cases**:  
- The trajectory does not test whether `expand_account` would succeed if applied, as it was never attempted.  
- Alternative explanations (e.g., dependencies on `account_index` or `dictionary_attached`) are not ruled out but remain untested.  

**Observations from R18**:  
- `expand_store` and `expand_period` consumed work units and calls but did not fulfill the required output.  
- The publication failure at step 4 confirms the absence of `account_expanded` as the critical missing condition.  

**Conclusion**:  
The evidence rules out non-account expansion tools (`expand_store`, `expand_period`) as solutions for `account_expanded`. The untested possibility is that applying `expand_account` would complete the required output, enabling successful publication.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Indexing Accounts Post-Expansion**

**Supported Rule**:  
To generate the required `account_index` output, the `index_accounts` tool must be executed **after** expanding the account group (`expand_account`). This is inferred from the trajectory where `expand_account` produced `source_rows`, but the required `account_index` was missing, leading to publication rejection. The `index_accounts` tool explicitly produces `account_index` and depends on `source_rows` (available post-expansion).

**Applicability**:  
- **Required for deliverable**: The work order targets `account_index`, which is only generated by `index_accounts`.  
- **Prerequisite**: `expand_account` must be completed to expose `source_rows`, which are needed as input for `index_accounts`.  
- **Order dependency**: `index_accounts` cannot be applied until `expand_account` is executed (as seen in trajectory R19, where `source_rows` appeared only after `expand_account`).  

**Unresolved Cases**:  
- **Untested possibility**: Whether `load_dictionary` (which attaches an account dictionary) is required for `index_accounts` to function. The trajectory does not test this, as `dictionary_attached` was not in `available_outputs` during the failed attempt.  
- **Alternative explanation**: The failure to publish might also stem from missing `dictionary_attached`, but this is not ruled out by the evidence.  

**Evidence from Trajectory R19**:  
- After `expand_account`, `source_rows` became available but `account_index` was absent.  
- Publication failed, confirming that `account_index` was not generated.  
- The minimal call count (3) suggests that `index_accounts` (1 call) + `expand_account` (1 call) + `publish` (1 call) would suffice, but the trajectory used 4 calls due to redundant inspections.  

**Conclusion**:  
The skill emphasizes that `index_accounts` is a mandatory step after `expand_account` to fulfill the deliverable. Alternative dependencies (e.g., `load_dictionary`) remain untested but are not excluded by the evidence.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Work Order `ledger-r10-training-20`

**Supported Rule:**  
To generate `source_rows`, perform **`index_accounts`**, **`expand_account`**, and **`expand_period`** in sequence. These steps establish the required data structure for the deliverable, as observed in trajectory **R20** (steps 1–3). The availability of `source_rows` in the worksheet after `expand_account` confirms this dependency.

**Applicability:**  
This rule applies when the base worksheet lacks `source_rows` and requires account and period expansion to unlock it. The steps are necessary to meet the work order’s target of delivering one original posting per row with metadata.

**Unresolved Cases:**  
- The failed publication in **R20** (step 6) suggests that `source_rows` alone may not satisfy the deliverable. Additional processing (e.g., `map_lines`, `aggregate`) or validation checks might be required, but this is untested in the evidence.  
- Alternative explanations for the publication failure include incomplete data formatting, missing `store_expanded` linkage, or unmet resource constraints (e.g., work units).  

**Observations from R20:**  
- `index_accounts` (step 1) and `expand_account` (step 3) are critical for generating `source_rows`.  
- `expand_period` (step 2) is required to unlock period-specific data, though its direct role in `source_rows` generation is unclear.  
- The evidence **rules out** that `source_rows` is automatically available from the base worksheet or `store_expanded` alone.  

**Untested Possibility:**  
The deliverable might require `mapped_rows` or `store_totals` alongside `source_rows`, but this was not validated in **R20**. Future tasks should test whether publication succeeds after completing all steps up to `aggregate` (as in **R20**) or if further actions are needed.
</trajectory_skill>