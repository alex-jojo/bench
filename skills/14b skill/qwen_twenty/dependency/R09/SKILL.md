<trajectory_skill id="R01">


### Provisional Skill: Store Expansion for Key Materialization

**Supported Rule**:  
When the required output is `store_expanded`, performing the `expand_store` operation is sufficient to meet the deliverable. This trajectory confirms that no additional steps (e.g., indexing accounts, loading dictionaries) are required in this case. The `expand_store` operation directly produces the needed `store_expanded` output, enabling successful publication.

**Applicability**:  
This applies to tasks where the target is to materialize the store key on records, and the worksheet already contains the supplier's batch. The example shows that `expand_store` alone fulfills the requirement, as the publication was accepted after this step.

**Unresolved Cases**:  
- **Untested Possibilities**: Other workflows might require intermediate steps (e.g., `map_lines` or `aggregate`) if the deliverable depends on further processing beyond `store_expanded`.  
- **Ruled Out**: This case does not require `index_accounts`, `load_dictionary`, or `map_lines`, as their outputs were not needed to satisfy the target. However, this does not universally rule out their necessity in other scenarios.

**Observations**:  
- Trajectory `R01` achieved success by calling `expand_store` (step 2) and publishing (step 4).  
- The `inspect` calls (steps 1 and 3) were not strictly necessary for success but were performed.  
- The terminal outcome confirms `store_expanded` was correctly produced and published.  

**Alternative Explanations**:  
While this trajectory demonstrates `expand_store` sufficiency, other configurations (e.g., nested group expansions or dependencies on account mappings) might alter this rule. Further testing is needed to generalize.
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: Period Expansion Requirement

**Supported Rule**:  
To fulfill a work order requiring `period_expanded`, the `expand_period` tool must be applied directly. This action produces the required output and is necessary for publication.  

**Applicability**:  
- **Observations**: In trajectory R02, the required output `period_expanded` was achieved via `expand_period` (step 3), enabling successful publication (step 4).  
- **Dependencies**: No evidence links `expand_store` to `expand_period` as a prerequisite. The initial missing output `store_expanded` was addressed but not required for the work order's target.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_store` be omitted? The trajectory shows it was applied, but the evidence does not confirm whether it was strictly necessary.  
- **Alternative Explanation**: The `expand_store` step may have been a redundant action, as the work order’s target only required `period_expanded`.  

**Conclusion**:  
Use `expand_period` to generate `period_expanded` for publication. Avoid unnecessary expansions like `expand_store` unless explicitly required by the task. The evidence does not rule out alternative workflows but confirms `expand_period` as the critical step.  

**Citations**:  
- Trajectory R02: `expand_period` (step 3) produced `period_expanded`, enabling publication (step 4).  
- Initial missing outputs included `store_expanded`, but the work order’s target did not require it.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Account Expansion Dependency

**Supported Rule**:  
To materialize `account_expanded` for an account handoff task, **expand outermost groups** (e.g., `store` and `period`) before expanding the account group. This sequence ensures prerequisites are met for the account expansion operation.

**Applicability**:  
- Observed in trajectory **R03**: Expanding `store` (step 1) → `period` (step 2) → `account` (step 3) successfully generated `account_expanded`, meeting the deliverable.  
- The `expand_account` operation required prior expansion of outer groups, as indicated by the incremental availability of outputs (`store_expanded`, `period_expanded`, then `account_expanded`).  

**Unresolved Cases**:  
- **Untested Possibility**: If the account group is not nested within store/period, direct `expand_account` might suffice (no evidence here).  
- **Evidence-Ruled-Out Case**: Expanding `account` alone without prior expansion of outer groups would fail (trajectory R03’s success depends on this sequence).  

**Alternative Explanations**:  
- The order of expansions (store → period → account) might be specific to the worksheet’s structure. Other configurations (e.g., period first) could work but were not tested.  
- The `account_expanded` output might have been achievable via a different path (e.g., `index_accounts` or `map_lines`) if the worksheet’s dependencies differed.  

**Preserved for Future Tasks**:  
- Always inspect available outputs and dependencies before expanding nested groups.  
- Prioritize expanding outermost groups when the required output depends on nested structures.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule**:  
When the required output is `dictionary_attached` and the worksheet already contains the supplier's batch (as in starting_stock), the necessary action is to call `load_dictionary` immediately. This produces the required output in one step, followed by `publish` to complete the order.  

**Applicability**:  
- Observed in trajectory **R04**: The task "Dictionary handoff" required `dictionary_attached`. The correct action was `load_dictionary` (step 2), which directly produced the required output. No other operations (e.g., expansions, mappings) were needed.  
- Confirmed by the terminal outcome: `task_success` with `correct_submission` after `load_dictionary` and `publish`.  

**Unresolved Cases**:  
- This does not rule out scenarios where additional prerequisites (e.g., account indexing or expansions) might be required for dictionary attachment in other configurations.  
- A single example cannot confirm that `load_dictionary` is universally sufficient for all "dictionary handoff" tasks.  

**Alternative Explanations**:  
- The trajectory did not test whether `inspect` was necessary before `load_dictionary` (though it was used here for state verification).  
- The `starting_stock` included `account_index`, but this was unused in this case, suggesting it may not be a prerequisite for `load_dictionary`.  

**Observations**:  
- Trajectory R04 establishes that `load_dictionary` is a valid path for achieving `dictionary_attached` when no conflicts or dependencies exist.  
- The evidence does not confirm whether `load_dictionary` would fail if called after other operations (e.g., expansions).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Mapping Lines for Reporting-Line Detail

**Supported Rule:**  
When the deliverable requires `mapped_rows` (assigning reporting lines to source accounts), the necessary processing sequence is:  
1. **Load the account dictionary** (`load_dictionary`) to attach the supplier's reference data.  
2. **Expand the account group** (`expand_account`) to expose source rows for mapping.  
3. **Map lines** (`map_lines`) to assign reporting lines to each original posting.  

**Applicability:**  
This sequence was validated in trajectory **R05**. The `load_dictionary` and `expand_account` steps ensured prerequisites (dictionary attachment and source rows) were met before `map_lines` could generate `mapped_rows`. Publication succeeded immediately after mapping, confirming the deliverable was complete.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `map_lines` be applied without explicitly expanding the account group if `source_rows` are already available via `starting_stock`?  
- **Evidence-Ruled-Out Case:** The trajectory confirms that `map_lines` cannot be applied before `expand_account` (as `source_rows` were not available until after expansion).  

**Alternative Explanations:**  
While this sequence worked for R05, other trajectories might require different prerequisites (e.g., `index_accounts` or `load_dictionary` might be redundant if the workbook already contains the dictionary). However, the observed steps in R05 align with the public interface's dependency rules.  

**Cited Observations:**  
- Trajectory **R05** steps 1–4 show the sequence `load_dictionary` → `expand_account` → `map_lines` → `publish` succeeded with no voided candidates.  
- The `available_outputs` after `expand_account` included `source_rows`, which were required for `map_lines`.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Index, Load, Map, Publish for Reporting-Line Detail**

**Supported Rules:**  
- To deliver `mapped_rows` (required output), **`index_accounts`** must first create an `account_index`, followed by **`load_dictionary`** to attach the account dictionary, then **`map_lines`** to assign reporting lines. This sequence was confirmed in trajectory **R06** (steps 1–3), which achieved `mapped_rows` with 3 processing calls and succeeded on publication (step 4).  
- **`publish`** is valid once `mapped_rows` is available, as demonstrated by the accepted submission in R06.  

**Applicability:**  
- This sequence applies when the starting_stock includes `source_rows` and expansions (`account_expanded`, `period_expanded`, `store_expanded`) are already present (as in R06). No expansion steps were needed here.  

**Unresolved Cases:**  
- **Untested possibilities:** Whether expansions (e.g., `expand_account`) are required if starting_stock lacks them.  
- **Evidence rules out:** Aggregation (`aggregate`) or dictionary attachment (`load_dictionary`) being prerequisites for `map_lines` in this context, as R06 succeeded without them.  

**Alternative Explanations Preserved:**  
- Other workflows might require expansions or different ordering if starting_stock is incomplete. This rule is provisional and context-dependent.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Optimal Workflow for Store Close Schedule

**Supported Rules:**
- **Load dictionary first** (`load_dictionary`) to attach the account dictionary, enabling subsequent mapping operations. This is required before `map_lines` can assign reporting lines.
- **Map lines next** (`map_lines`) to generate `mapped_rows`, a prerequisite for aggregation.
- **Aggregate directly** (`aggregate`) to produce `store_totals`, the required deliverable. No intermediate expansions (e.g., `expand_store`) are needed if `store_expanded` is already in `starting_stock`.
- **Publish immediately** after aggregation completes, as all required outputs (`store_totals`) are met.

**Applicability:**
- When `starting_stock` includes `account_expanded`, `period_expanded`, `store_expanded`, and `source_rows`, avoid redundant expansions. Reuse these pre-existing outputs to minimize calls.
- The sequence `load_dictionary → map_lines → aggregate → publish` is optimal for this task structure, requiring only 4 calls (matches `minimum_total_calls`).

**Unresolved Cases:**
- **Untested possibility:** If `store_expanded` were missing from `starting_stock`, would `expand_store` be required before aggregation? (Not tested here; evidence rules out this need in this case.)
- **Alternative explanations:** The success here may depend on the supplier’s batch already containing fully expanded groups. If expansions were missing, the workflow might fail at `aggregate` due to missing prerequisites.

**Evidence from Trajectory R07:**
- `load_dictionary` (step 1) attached the dictionary, enabling `map_lines` (step 2).
- `map_lines` generated `mapped_rows`, allowing `aggregate` (step 3) to produce `store_totals`.
- `publish` (step 4) succeeded because all required outputs were met, with no conflicts or voided candidates.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Account Expansion for Source Rows

**Supported Rule:**  
When the deliverable requires `source_rows` (original postings with period, store, source account, and signed amount), expanding the account group via `expand_account` is necessary to generate this output. This was confirmed in trajectory **R08**, where `source_rows` appeared in `available_outputs` *after* `expand_account` was executed (Step 3), enabling immediate publication (Step 4).

**Applicability:**  
This rule applies when:  
- The target deliverable explicitly requires `source_rows`.  
- The initial `available_outputs` lack `source_rows` but include prerequisites like `account_index` and `dictionary_attached` (as in R08).  

**Unresolved Cases:**  
- Whether `source_rows` could be generated through alternative paths (e.g., combining `expand_store` + `expand_period` + other operations) remains untested. The evidence here only confirms that `expand_account` is sufficient, not necessarily the only method.  
- The interplay between `expand_store`/`expand_period` and `expand_account` (e.g., whether they must be executed in a specific order) is not fully clarified, though R08 succeeded with `expand_store` → `expand_period` → `expand_account`.

**Cited Evidence:**  
- Trajectory **R08**: `expand_account` produced `source_rows` (observed in Step 3's `available_outputs`).  
- Publication succeeded immediately after `expand_account` (Step 4), confirming `source_rows` met the deliverable.  

**Alternative Explanations Preserved:**  
- Other trajectories might require additional steps (e.g., `map_lines` or `aggregate`) to generate `source_rows`, depending on the worksheet structure.  
- The necessity of `expand_store`/`expand_period` prior to `expand_account` in this case may be coincidental or tied to the specific worksheet configuration.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Account Expansion Precedes Indexing

**Supported Rule**:  
To generate the `account_index` output, the `expand_account` operation must be completed first. This is required because `index_accounts` depends on the `account_expanded` output (as seen in trajectory **R09**, steps 2 → 3). The evidence confirms that `expand_account` unlocks the necessary data structure for `index_accounts` to produce the `account_index`.

**Applicability**:  
This rule applies when the deliverable explicitly requires `account_index` and the starting stock lacks `account_expanded`. In **R09**, the initial missing outputs included `account_expanded`, and the successful workflow prioritized expanding the account group before indexing.

**Unresolved Cases**:  
- **Untested Possibility**: Could `load_dictionary` or other tools (e.g., `map_lines`) be interleaved with `expand_account` without conflict? The trajectory does not test this.  
- **Evidence-Ruled-Out Case**: Attempting `index_accounts` without first expanding the account group would void the candidate (per public instructions), as confirmed by the failure consequences described in the task context.

**Alternative Explanations**:  
While the trajectory shows `expand_account` → `index_accounts`, the task context allows reordering of "independent legal operations." However, the dependency between `account_expanded` and `index_accounts` is implicit in the tool's prerequisites and was validated here.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**When the required output is `mapped_rows` and the starting_stock includes `store_expanded` and `account_index`, perform the sequence: `expand_period` → `load_dictionary` → `expand_account` → `map_lines` → `publish`.**  

#### Observations:  
- **Established Requirements**:  
  - `expand_account` is needed to unlock `source_rows` (prerequisite for `map_lines`).  
  - `load_dictionary` attaches necessary metadata for mapping.  
  - `expand_period` and `expand_account` must precede `map_lines` to ensure all grouping contexts are open.  
  - Publication succeeds only after `mapped_rows` is generated.  

- **Untested Possibilities**:  
  - Whether `expand_store` or `aggregate` could be omitted in similar cases (not required here due to starting_stock).  
  - Alternative orders of `expand_period` and `expand_account` (reordering may not invalidate the workflow).  

- **Evidence-Ruled-Out Cases**:  
  - Aggregation (`aggregate`) is unnecessary when the deliverable is `mapped_rows` (not `store_totals`).  
  - Reusing `source_rows` from prior steps is invalid if they are not explicitly in starting_stock.  

#### Notes:  
This rule applies to trajectories where `source_rows` are not preloaded and `mapped_rows` is the sole deliverable. A single example cannot confirm universal applicability (e.g., cases with missing `account_index` or different deliverables).  
**Trajectory ID**: R10.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Expand Account Before Period**

**Observations:**  
In trajectory R11, attempting to expand the period group (`expand_period`) failed irreversibly after indexing accounts and loading the dictionary but before expanding the account group. The available outputs at the time of failure included `account_index` and `dictionary_attached`, but not `account_expanded`. This establishes that **`expand_period` requires `account_expanded` to be present** as a prerequisite. The failure occurred because the account group was not yet expanded, violating a dependency implied by the tool's behavior.

**Untested Possibility:**  
Whether `expand_period` also depends on `store_expanded` or other outputs (e.g., `mapped_rows`) remains untested in this case. The evidence does not rule out additional prerequisites beyond `account_expanded`.

**Applicability:**  
This rule applies when the target deliverable requires `period_expanded` and the account group is nested or dependent on account-level processing. Prioritize `expand_account` before `expand_period` to avoid irreversible voiding.

**Unresolved Cases:**  
- Whether `expand_period` depends on other outputs (e.g., `store_expanded`) or if the failure was due to insufficient work units (though work units were sufficient here).  
- Whether `index_accounts` or `load_dictionary` alone are sufficient to enable `expand_period` (they are not, based on this case).  

**Cited Trajectory:**  
- **R11**: `expand_period` failed after `index_accounts` and `load_dictionary`, but before `expand_account`, confirming the dependency on `account_expanded`.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule:**  
To attach the account dictionary (`dictionary_attached`), the `index_accounts` operation must be completed before invoking `load_dictionary`. This establishes the prerequisite linkage between account indexing and dictionary attachment.

**Applicability:**  
Observed in trajectory **R12**: After expanding the account group (`expand_account`), the agent attempted `load_dictionary` directly, which caused a permanent candidate void. This rules out skipping `index_accounts` as a valid path. The evidence suggests `index_accounts` (producing `account_index`) is a required prerequisite for `load_dictionary`.

**Unresolved Cases:**  
- Whether other operations (e.g., `map_lines`, `aggregate`) might also influence `load_dictionary` success.  
- If `index_accounts` is universally required for `load_dictionary` across all cases (this single example cannot confirm an "always" rule).

**Alternative Explanations Preserved:**  
The failure in R12 might also stem from missing resources or invalid input data, but the trajectory explicitly shows `index_accounts` was never executed before `load_dictionary`, making it the most likely culprit.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Store Expansion as a Prerequisite for Account Expansion

**Observations Establish:**  
- In trajectory **R13**, calling `expand_store` successfully generated the `store_expanded` output (step 2), which was required for progress.  
- Subsequent attempts to call `expand_account` immediately voided the candidate (step 4), indicating a dependency or prerequisite was unmet.  
- The `account_index` was present in starting_stock, but `expand_account` still failed, suggesting additional conditions (e.g., dictionary attachment, mapping, or resource allocation) may be required.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Ruled Out:** `expand_account` cannot be applied directly after `expand_store` without additional steps (e.g., `load_dictionary`, `map_lines`, or `index_accounts`).  
- **Untested:** Whether `expand_account` would succeed if preceded by `load_dictionary` or if the `account_index` was preprocessed.  

**Applicability & Limitations:**  
- This skill applies to workflows requiring `account_expanded` output, suggesting `expand_store` may be a necessary precursor. However, the exact dependency chain remains unresolved.  
- A single example cannot confirm universal rules (e.g., "always expand store first"). Alternative explanations (e.g., resource exhaustion, missing prerequisites) remain plausible.  

**Cited Trajectory:** R13 (steps 2–4).
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Prerequisite for Indexing Accounts

**Observations:**  
In trajectory **R14**, attempting `index_accounts` immediately after `expand_store` caused an irreversible failure (`candidate_void`). The available outputs at that step included `account_index` (from starting_stock) but not `dictionary_attached`. This suggests that `index_accounts` requires the account dictionary to be loaded via `load_dictionary` before execution.

**Supported Rule:**  
- **`load_dictionary` must precede `index_accounts`** to avoid voiding the candidate. The evidence rules out using `index_accounts` without first attaching the dictionary.

**Unresolved Cases:**  
- Alternative explanations (e.g., `account_index` in starting_stock bypassing the need for `load_dictionary`) remain untested. The failure could also stem from incomplete preprocessing, but the trajectory does not confirm this.

**Applicability:**  
This rule applies when `index_accounts` is required and the account dictionary is not already attached. Future tasks should prioritize `load_dictionary` before `index_accounts` to avoid voiding the candidate.  

**Cited Trajectory:**  
- **R14**: `index_accounts` failed after `expand_store` without prior `load_dictionary`.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Account Expansion Required Before Mapping

**Supported Rule**:  
To perform `map_lines`, the prerequisite `source_rows` must be available. This requires prior execution of `expand_account` to generate `account_expanded`, which provides the necessary source data.  

**Applicability**:  
- Observed failure in trajectory **R15** when `map_lines` was called without `source_rows` (missing from `available_outputs`).  
- `expand_account` was not executed in the trajectory, leaving `account_expanded` and `source_rows` ungenerated.  

**Evidence Rules Out**:  
- Direct use of `map_lines` without first expanding the account group via `expand_account`.  

**Untested Possibility**:  
- Whether `expand_period` or `expand_store` could indirectly provide `source_rows` (unconfirmed; no evidence supports this).  

**Unresolved Cases**:  
- Whether `source_rows` could be derived from `base_worksheet` or other starting_stock items (not explicitly ruled out).  

**Trajectory Reference**:  
- **R15**: `map_lines` triggered irreversible failure due to missing `source_rows`, confirming dependency on `expand_account`.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Account Dictionary Attachment Precedence for Mapping

**Observations:**  
In trajectory R16, the `map_lines` operation failed (voided the candidate) after `expand_account`, `index_accounts`, but **without** prior use of `load_dictionary`. The available outputs at the time of mapping included `source_rows` (from `expand_account`) and `account_index` (from `index_accounts`), but **not** `dictionary_attached`. This suggests that the absence of the attached dictionary may have caused the mapping failure, as the tool might rely on dictionary data for line assignments.

**Established Rules:**  
- `map_lines` requires the account dictionary to be attached (`dictionary_attached`) before execution.  
- The failure in R16 occurred despite having `source_rows` and `account_index`, indicating that `load_dictionary` is a **prerequisite** for `map_lines` in this context.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** `map_lines` can be executed without `dictionary_attached` (evidenced by the voided candidate in R16).  
- **Untested:** Whether `load_dictionary` is always required for `map_lines` (other trajectories may vary).  

**Alternative Explanations:**  
- The failure might stem from an incomplete `account_index` or missing period/store expansions, but the trajectory explicitly shows `period_expanded` and `store_expanded` were present. The most direct missing link is the unattached dictionary.  

**Applicability:**  
This skill applies when `map_lines` is used in workflows requiring account-specific mappings. Always check for `dictionary_attached` before invoking `map_lines`.  

**Unresolved Cases:**  
- Whether `load_dictionary` is universally required for `map_lines` across all configurations (requires further testing).
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Mapping Before Aggregation

**Supported Rule:**  
To deliver `mapped_rows` (required for "Reporting-line detail"), **`map_lines` must be applied to `source_rows` after ensuring `dictionary_attached` is present**. This produces the required output directly, avoiding invalid operations like `aggregate` which depend on `store_totals` (not part of this deliverable).

**Applicability:**  
- **Confirmed Prerequisite:** `load_dictionary` is necessary before `map_lines` (as seen in trajectory R17: `dictionary_attached` was loaded before attempting mapping).  
- **Invalid Step:** Applying `aggregate` without `store_totals` (which requires prior mapping and grouping) voids the candidate (trajectory R17: `aggregate` failed immediately).  

**Unresolved Cases:**  
- Whether `expand_store` or `index_accounts` are required for `map_lines` (not tested in this trajectory).  
- Alternative paths involving `account_expanded`/`period_expanded` (not ruled out, but irrelevant to `mapped_rows`).  

**Observations from R17:**  
- `load_dictionary` succeeded (added `dictionary_attached`).  
- `aggregate` failed due to missing `store_totals` (which requires prior mapping).  
- `map_lines` was never attempted, but is implied necessary to fulfill the deliverable.  

**Conclusion:**  
Always prioritize `map_lines` on `source_rows` after `load_dictionary` to achieve `mapped_rows`. Avoid `aggregate` unless `store_totals` is explicitly required (not the case here).
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Expand Account Group for Required Output

**Supported Rule**:  
When the required deliverable is `account_expanded` (as in trajectory R18), the `expand_account` tool must be applied to materialize source account codes. This is necessary even if other expansions (e.g., `expand_store`, `expand_period`) are performed, as they do not fulfill the specific requirement for `account_expanded`.

**Applicability**:  
- **Prerequisites**: The worksheet must already include `account_index` and `dictionary_attached` (from starting_stock in R18).  
- **Action**: Use `expand_account` to generate `account_expanded` before publishing.  
- **Observation**: In R18, the failed publication occurred because `account_expanded` was never produced, despite completing `expand_store` and `expand_period`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` be bypassed if `account_expanded` is already present in starting_stock? (Not confirmed here.)  
- **Evidence-Ruled-Out Possibility**: Expanding store/period groups alone (as in R18) is insufficient to meet the `account_expanded` deliverable.  

**Trajectory Reference**:  
- R18: `expand_account` was never called, leading to a failed publication despite completing other expansions. The required output `account_expanded` was missing from available_outputs at termination.  

**Alternative Explanations**:  
- If `account_expanded` were already in starting_stock, `expand_account` might be skipped. However, this case explicitly requires it, per the work order.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment Protocol

**Established Rule**:  
To achieve the `dictionary_attached` output required for the "Dictionary handoff" task, the `load_dictionary` tool **must be invoked explicitly**. Observations from trajectory R19 confirm that the publication failed despite completing `expand_account` and inspecting the worksheet, as the required `dictionary_attached` output was never generated. The `load_dictionary` tool is the **only mechanism** in the interface that produces this output.

**Applicability**:  
This rule applies when the target deliverable explicitly requires `dictionary_attached` and the starting_stock does not already include it. In R19, the starting_stock contained `base_worksheet`, `period_expanded`, and `store_expanded`, but not `dictionary_attached`, necessitating the use of `load_dictionary`.

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**: Using `expand_account`, `inspect`, or other tools to indirectly generate `dictionary_attached` (as seen in R19, where these steps failed to produce the required output).  
- **Untested**: Whether `load_dictionary` requires prior expansion of account groups (e.g., `expand_account`) as a prerequisite. While `expand_account` was used in R19, it did not enable `load_dictionary` to succeed, suggesting independence, but this remains unconfirmed.

**Alternative Explanations Preserved**:  
The failure in R19 could theoretically stem from missing prerequisites for `load_dictionary` (e.g., an unexpanded account group or missing batch metadata). However, the evidence does not confirm this, and the tool’s description does not specify such dependencies. Thus, the skill focuses on the confirmed necessity of `load_dictionary` rather than speculative prerequisites.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Avoid `map_lines` When Deliverable Requires `source_rows`**

**Observations from Trajectory R20:**  
- The required output was `source_rows`, which became available after `expand_account` (Step 3).  
- `map_lines` (Step 4) replaced `source_rows` with `mapped_rows`, rendering the required output unavailable for publication.  
- Despite completing `aggregate` and generating `store_totals`, the failed publication suggests the deliverable required `source_rows` (not `mapped_rows` or `store_totals`).  

**Supported Rule:**  
- If the deliverable requires `source_rows`, **do not** apply `map_lines`, as it irreversibly replaces `source_rows` with `mapped_rows`, violating the publication requirement.  

**Untested Possibility vs. Evidence-Ruled-Out Cases:**  
- **Untested:** Whether `source_rows` could be preserved by reordering operations (e.g., publishing before `map_lines`).  
- **Ruled Out:** `map_lines` is not compatible with deliverables requiring `source_rows` (confirmed by the trajectory’s failed publication after `map_lines`).  

**Alternative Explanations Preserved:**  
- The work order might have required both `source_rows` and `mapped_rows`, but the trajectory’s terminal feedback indicates `source_rows` was the sole target.  
- The `aggregate` step’s output (`store_totals`) may have been irrelevant to the deliverable, but this remains unconfirmed.  

**Applicability:**  
- This rule applies to tasks where `source_rows` is explicitly required and `map_lines` is not part of the processing chain.  
- Reordering steps (e.g., publishing before `map_lines`) is untested but may resolve the issue if the deliverable permits partial outputs.
</trajectory_skill>