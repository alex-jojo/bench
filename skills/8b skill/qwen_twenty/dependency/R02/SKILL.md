<trajectory_skill id="R01">


### Provisional Skill: **Direct Expansion for Period Handoff**

**Supported Rule**:  
If the required output is `period_expanded` and the worksheet already contains the base batch, expanding the period group (`expand_period`) directly produces the required output, enabling immediate publication.  

**Applicability**:  
This rule applies when the work order explicitly requires `period_expanded` as the deliverable and no other grouping (e.g., store, account) is needed. It assumes the base worksheet is preloaded and no prior processing (e.g., mapping, indexing) is required.  

**Unresolved Cases**:  
- **Alternative Path**: If additional groupings (e.g., store or account) were required, this trajectory would fail. However, the evidence here rules out such dependencies for this specific task.  
- **Generalization Limitation**: This example does not establish whether `expand_period` is sufficient in all cases (e.g., when other outputs like `store_expanded` are also needed).  

**Citation**:  
Trajectory `R01` demonstrates that `expand_period` alone achieves the required output (`period_expanded`), allowing publication without further steps. The terminal success confirms this path is valid for the given conditions.  

**Note**: This skill is provisional and cannot be generalized to all scenarios. Other trajectories may require additional steps (e.g., `load_dictionary`, `map_lines`) depending on the work order's requirements.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Store Expansion for Handoff  
**Supported Rule:** To fulfill a "store_expanded" requirement, expand the store group directly. This action produces the required output and enables publication.  
**Applicability:** Valid when the target deliverable explicitly requires "store_expanded" and no other grouping expansions (e.g., period or account) are needed.  
**Unresolved Cases:** Expanding other groups (e.g., period) may be optional or context-dependent, as seen in trajectory R02, where "expand_period" was performed but not strictly required for success.  
**Observations:**  
- Trajectory R02 achieved the goal by expanding "store" (step 3) and publishing (step 4), bypassing the need for "expand_period."  
- The evidence does not rule out scenarios where additional expansions (e.g., period) might be necessary, but this instance confirms that store expansion alone suffices.  
**Caveat:** A single example cannot establish an "always" rule. Alternative workflows involving other expansions remain plausible but untested here.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill:  
**"Expand the account group (`expand_account`) to produce `account_expanded` when the target requires materializing source account codes. Publish immediately after achieving the required output, as subsequent steps are unnecessary for this deliverable."**

---

### Observations & Applicability:  
1. **Established Rule**:  
   - The trajectory (R03) demonstrates that `expand_account` directly generates `account_expanded`, which matches the work order's required output. This confirms that expanding the account group is sufficient to meet the target.  
   - The publication step (`publish`) was successful after `account_expanded` was available, indicating that no further processing (e.g., `map_lines`, `load_dictionary`, or `aggregate`) was required for this instance.  

2. **Untested Possibility**:  
   - The absence of steps like `load_dictionary` or `map_lines` in the trajectory does not invalidate their potential necessity in other cases. However, this instance's success rules out their requirement for the specific deliverable of `account_expanded`.  

3. **Alternative Explanations**:  
   - While other tools (e.g., `expand_period`, `expand_store`) were executed, their inclusion may not be strictly necessary for achieving `account_expanded`. This could reflect the flexibility of reordering independent operations, as permitted by the interface.  

---

### Constraints:  
- **Applies Only When**: The required output is `account_expanded` and the worksheet already contains the supplier's batch (`base_worksheet`).  
- **Does Not Apply When**: Additional outputs (e.g., `mapped_rows`, `store_totals`) are explicitly required, or prerequisites for `expand_account` (e.g., `dictionary_attached`) are missing.  
- **Unresolved Case**: The trajectory does not address scenarios where `account_expanded` depends on other pre-processing steps (e.g., dictionary loading), leaving such dependencies as potential variables in other instances.  

**Cited Trajectory**: R03 (synthetic, successful publication with 4 calls).
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Account Index Delivery Workflow

**Supported Rule**:  
To deliver the account index, first generate it using `index_accounts`, then inspect to confirm its availability, and finally publish. This sequence ensures the output is validated before submission.

**Applicability**:  
This workflow applies when the target deliverable is `account_index`, and the starting stock includes `dictionary_attached`. It assumes the `index_accounts` tool is the sole method to produce the required output, and publication requires explicit confirmation of output presence.

**Observations**:  
- **Step 2** (`index_accounts`) successfully produces `account_index`, reducing available outputs to include it.  
- **Step 3** (`inspect`) verifies `account_index` is available, confirming no prior voiding.  
- **Step 4** (`publish`) is accepted, completing the task with 4 calls (though the minimum possible is 2).  

**Unresolved Cases**:  
- **Alternative Path**: Could `publish` be called directly after `index_accounts` without re-inspection? The trajectory includes an extra `inspect`, but the terminal outcome does not confirm whether this step was strictly necessary.  
- **Generalization**: This sequence may not apply if the `account_index` is generated via a different tool or if publication bypasses inspection.  

**Citation**:  
Trajectory `R04` (synthetic) demonstrates the workflow, with `index_accounts` producing `account_index` and `inspect` confirming its availability before publication. The terminal success confirms the validity of this sequence in this context.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill:  
**"For a target requiring `mapped_rows`, sequence `index_accounts` → `expand_account` → `map_lines` → `publish` when `dictionary_attached` and `source_rows` are already available. This path avoids unnecessary expansions (e.g., `expand_period`, `expand_store`) if the deliverable does not depend on period/store grouping."**

---

### Observations & Rules:  
1. **Necessary Steps**:  
   - `index_accounts` (produces `account_index`) and `expand_account` (produces `account_expanded`) are prerequisites for `map_lines` to generate `mapped_rows`.  
   - `publish` is required to finalize the deliverable.  
   - **Evidence**: Trajectory R05 succeeded by following this sequence, with `mapped_rows` being the required output.  

2. **Excluded Possibilities**:  
   - Expanding `period` or `store` groups (`expand_period`, `expand_store`) is unnecessary here, as the target does not require aggregation over those dimensions.  
   - **Evidence**: The trajectory did not use these tools, and the deliverable was achieved without them.  

3. **Unresolved Cases**:  
   - If the target required period/store grouping (e.g., `store_totals`), expansions like `expand_period` or `expand_store` might be needed.  
   - **Note**: This instance does not test such scenarios, so the rule is limited to the given context.  

---

### Applicability:  
- **Valid for**: Work orders requiring `mapped_rows` with pre-existing `dictionary_attached` and `source_rows`.  
- **Invalid for**: Cases where period/store grouping or additional expansions are explicitly required.  

**Cited Trajectory**: R05 (success via 4 calls, no voided steps).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rules:**  
1. **Dictionary Attachment Prerequisite:** `load_dictionary` must precede `index_accounts` to establish the account mapping framework.  
2. **Indexing Before Mapping:** `index_accounts` is required to generate `account_index`, which is a prerequisite for `map_lines` to assign reporting lines to source accounts.  
3. **Final Publication:** Once `mapped_rows` is produced, `publish` must be called immediately to submit the deliverable, as delayed publication risks resource exhaustion or task failure.  

**Applicability:**  
This sequence applies when the target output is `mapped_rows` and the initial worksheet lacks `account_index` or `dictionary_attached`. It assumes the availability of `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  

**Unresolved Cases:**  
- If `account_index` or `dictionary_attached` already exists, this workflow skips those steps.  
- Alternative paths (e.g., using `aggregate` or `expand_*` tools) might be valid if the deliverable requires summarized data or nested groupings.  
- The example does not address scenarios where `map_lines` fails due to missing prerequisites (e.g., unattached dictionary).  

**Citation:** Trajectory R06 demonstrates success with this sequence, confirming its validity for the stated deliverable. However, it does not establish universal rules for all configurations.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill:  
**Sequence of Operations for Store Totals Generation**  
- **Rule**: To produce `store_totals`, execute `index_accounts` → `map_lines` → `aggregate` → `publish` in that order.  
- **Applicability**: Required when `starting_stock` includes `source_rows`, `dictionary_attached`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`), and the target deliverable is `store_totals`.  
- **Unresolved Case**: If `account_index` or `mapped_rows` are missing, aggregation fails. However, this trajectory confirms that the sequence avoids voiding the candidate by ensuring prerequisites are met.  

### Observations:  
- **Supported**: The trajectory’s success (terminal `task_success`: `true`) validates the sequence.  
- **Rules Out**: Skipping `index_accounts` or `map_lines` before `aggregate` would create missing prerequisites, leading to irreversible failure.  
- **Alternative**: Expansions like `expand_account`/`expand_period` were not used here, but their absence does not invalidate the sequence—only their necessity depends on the specific deliverable’s requirements.  

**Cited**: Trajectory `R07` (synthetic, optimal calls: 4).
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill:  
**"Expand period, store, and account groups in sequence to unlock source_rows for publication."**  

### Observations:  
- **Applicability**: In trajectory R08, expanding `period_expanded`, `store_expanded`, and `account_expanded` (steps 1–3) enabled `source_rows` to become available in the worksheet. Publishing after these expansions succeeded without requiring additional tools like `map_lines` or `aggregate`.  
- **Evidence Rules Out**: The absence of `map_lines` or `aggregate` in the trajectory suggests these tools are not prerequisites for this specific deliverable (source_rows) in this context.  
- **Untested Possibility**: Other workflows might require `map_lines` or `aggregate` if source_rows depend on mapping or aggregation steps. However, this trajectory demonstrates that expanding groups directly unlocks the required output.  
- **Alternative Explanations**: The availability of `source_rows` could depend on pre-existing data in the base worksheet or the supplier’s batch, not explicitly on the expansions.  

### Notes:  
This skill is context-specific to the deliverable "source_rows" and the starting_stock provided. It does not generalize to all cases, as other workflows may require additional tools or steps.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment Requirement

**Supported Rule**:  
When the target requires `dictionary_attached`, the `load_dictionary` tool must be applied **before** `publish` to ensure the worksheet meets the deliverable. This is critical for the publication to succeed, as evidenced by trajectory **R09** (step 3), where `load_dictionary` was executed and directly enabled the successful publication (step 4).  

**Applicability**:  
This rule applies specifically to work orders where `dictionary_attached` is the sole required output and the initial `starting_stock` does not include it. It assumes the account dictionary is not pre-attached to the base worksheet.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `load_dictionary` be applied after `publish` in alternative workflows? The evidence rules this out, as the trajectory shows `load_dictionary` must precede publication.  
- **Alternative Explanation**: Expanding groups like `account_expanded` (step 2) might be a prerequisite for `load_dictionary`, but the trajectory does not confirm this dependency. It could be coincidental or context-specific.  

**Observations**:  
- Trajectory **R09** confirms that `load_dictionary` (step 3) is the only step that produces `dictionary_attached`, which is required for publication.  
- The `inspect` step (step 1) verifies initial conditions, ensuring no prior `dictionary_attached` exists.  
- Skipping `load_dictionary` would void the candidate (per tool constraints), as seen in the terminal feedback (`candidate_voided`: false in step 3, but irreversible failure would occur if omitted).  

**Limitation**:  
This rule does not generalize to cases where `dictionary_attached` is already present in `starting_stock` or where multiple outputs are required.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**Sequence of Operations for Generating `mapped_rows`**  
- **Required Steps**:  
  1. Expand the store group (`expand_store`) to unlock store-level data.  
  2. Index accounts (`index_accounts`) to link source accounts to supplier records.  
  3. Expand the account group (`expand_account`) to access detailed account data.  
  4. Map lines (`map_lines`) to assign reporting lines to original postings.  
  5. Publish (`publish`) the worksheet once `mapped_rows` is available.  

**Observations**:  
- The trajectory confirms that these steps are necessary and sufficient to produce `mapped_rows` under the recorded conditions (e.g., starting_stock includes `period_expanded` and `dictionary_attached`).  
- Skipping any step (e.g., omitting `expand_store`) would leave prerequisites unmet, as evidenced by the initial missing outputs like `source_rows` and `store_expanded`.  

**Unresolved Cases**:  
- **Alternative Path**: Could `expand_period` or `load_dictionary` be substituted for `expand_store`? The evidence rules this out, as `expand_store` was explicitly required to unlock `source_rows` and `store_expanded` in this case.  
- **Generalization**: This sequence assumes the presence of `period_expanded` and `dictionary_attached` in starting_stock. Variations in initial outputs may require adjustments (e.g., `load_dictionary` if the dictionary is missing).  

**Applicability**:  
Valid for work orders requiring `mapped_rows` when `period_expanded` and `dictionary_attached` are preloaded, and store/account expansions are needed to unlock source data.  

**Caveats**:  
- A single trajectory cannot confirm this sequence works universally; other configurations may require additional steps (e.g., `aggregate` for totals).  
- If `mapped_rows` is already present in starting_stock, `map_lines` would be redundant.  

**Trajectory Reference**:  
Trajectory `R10` (synthetic) demonstrates this sequence successfully achieving `mapped_rows` and publication in 5 calls.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Store Expansion Prerequisites  
**Supported Rule**: Expanding a store group (`expand_store`) requires prior expansion of related groups (e.g., `account_expanded` or `period_expanded`) to avoid voiding the candidate.  
**Applicability**: This rule applies when the `expand_store` tool is used in a workflow where the store group depends on nested or dependent groups (e.g., accounts or periods) being expanded first.  
**Unresolved Cases**: The trajectory does not confirm whether `expand_store` can succeed without prior expansions, but the failure in **R11** (step 4) rules out its use in isolation. Other workflows may require different prerequisites.  
**Citations**: Trajectory **R11** (step 4) shows `expand_store` voiding the candidate, likely due to missing dependencies. The initial missing outputs included `account_expanded` and `period_expanded`, which were not processed before attempting `expand_store`.  

**Alternative Explanations**:  
- The failure could stem from unmet data requirements (e.g., missing mapped rows or dictionary attachment).  
- The order of operations might depend on the specific dataset, and `expand_store` could succeed in other contexts without prior expansions.  

**Actionable Insight**: Prioritize expanding nested groups (e.g., accounts, periods) before attempting store expansion to avoid voids. Verify dependencies via `inspect` before critical steps.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill:  
**Rule**: If the target output is `account_index`, then `load_dictionary` must be called before `index_accounts` to attach the necessary account dictionary. This is inferred from the failure of `index_accounts` in trajectory R12 when the dictionary was not attached.  

**Observations**:  
- Trajectory R12 failed at `index_accounts` (step 4) with a candidate void, despite `source_rows` being available after `expand_account` (step 3).  
- The `load_dictionary` tool was never invoked in the trajectory, and its output (`dictionary_attached`) was not in the available outputs at step 4.  
- The `index_accounts` tool’s prerequisite (the dictionary) was missing, leading to irreversible failure.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `index_accounts` succeed without `load_dictionary` if the dictionary is implicitly available?  
- **Evidence Rules Out**: The explicit failure in R12 confirms that `load_dictionary` is required for `index_accounts` to function.  

**Applicability**: This rule applies to workflows requiring `account_index` as a deliverable, ensuring the dictionary is attached before indexing.  
**Alternative Explanations**: The failure might also depend on other unobserved prerequisites (e.g., `source_rows` formatting), but the dictionary absence is the confirmed cause.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Account Expansion Dependency and Void Risk

**Supported Rule**:  
Expanding the `account_expanded` group may void the candidate if attempted without first completing prerequisite operations like `index_accounts` or `map_lines`, even if `expand_period` has been successfully applied.  

**Applicability**:  
This rule applies when the worksheet contains `base_worksheet` and `dictionary_attached` but lacks `account_index` or `mapped_rows` before attempting `expand_account`. The evidence from trajectory R13 shows that `expand_account` triggered a void when executed after `expand_period` but before these prerequisites.  

**Unresolved Cases**:  
- The trajectory does not confirm whether `index_accounts` or `map_lines` would resolve the void if applied before `expand_account`.  
- The failure could also stem from conflicting group expansions (e.g., period and account groups being mutually exclusive in this context).  

**Caveat**:  
A single trajectory cannot establish an "always" or "never" rule. Other workflows might succeed with `expand_account` if prerequisites are met.  

**Cited Evidence**:  
- Trajectory R13: `expand_account` caused a void (step 4) despite prior `expand_period` success (step 2).  
- Observations indicate missing `account_index` and `mapped_rows` in the worksheet at the time of failure.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill:  
**Avoid redundant `load_dictionary` calls when `dictionary_attached` is already in `starting_stock`.**  

### Observations:  
1. **Established Rule**: In trajectory R14, attempting to call `load_dictionary` after `dictionary_attached` was already in `starting_stock` resulted in a `candidate_void` (step 4). This confirms that reattaching a dictionary already present in the initial worksheet is invalid.  
2. **Ruled Out**: The evidence eliminates the possibility that `load_dictionary` is required if `dictionary_attached` is explicitly listed in `starting_stock`.  
3. **Untested Possibility**: If `dictionary_attached` were not in `starting_stock`, `load_dictionary` would be necessary. However, this scenario is not tested here.  

### Alternative Explanations:  
- The failure in R14 could stem from the tool's design (e.g., `load_dictionary` is idempotent but enforced as single-use).  
- The `starting_stock` might implicitly assume `dictionary_attached` is already valid, but this is not explicitly documented in the interface.  

### Applicability:  
This rule applies only when `dictionary_attached` is present in `starting_stock` and the task requires avoiding redundant operations. It does not generalize to cases where `dictionary_attached` is absent.  

**Citation**: Trajectory R14 (step 4) demonstrates the invalidity of reattaching a dictionary already in `starting_stock`.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Prerequisite Dependency for Mapping**

**Supported Rule:**  
`map_lines` requires the presence of `source_rows` to execute successfully. If `source_rows` are absent, `map_lines` will fail, voiding the candidate and ending the task.  

**Applicability:**  
This rule applies when the target deliverable involves mapping original postings to reporting lines (e.g., generating `mapped_rows`). It is critical to verify `source_rows` availability before invoking `map_lines`.  

**Observations:**  
- In trajectory **R15**, `map_lines` was attempted after `index_accounts` (which produced `account_index`), but failed due to missing `source_rows` (initially missing from `starting_stock`).  
- The failure invalidated the candidate, confirming that `source_rows` are a mandatory prerequisite for `map_lines`.  

**Unresolved Cases:**  
- **Untested Possibility:** Could alternative tools (e.g., `load_dictionary` or `expand_*` operations) indirectly generate `source_rows`?  
- **Evidence Rules Out:** The trajectory explicitly shows `source_rows` were not present in `starting_stock` or produced by prior steps, making their absence definitive.  

**Alternative Explanations:**  
- If `source_rows` were inadvertently generated by an unlogged step, the failure might be avoidable. However, the trajectory’s `initially_missing_outputs` explicitly lists `source_rows` as absent.  
- The sequence of operations (e.g., `index_accounts` followed by `map_lines`) may not align with the actual dependency chain, but the failure confirms the necessity of `source_rows`.  

**Actionable Guidance:**  
Always inspect for `source_rows` before invoking `map_lines`. If absent, prioritize generating them (e.g., via unlisted tools or reordering steps) to avoid premature voiding.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Prerequisite Dependency for `map_lines`**

**Supported Rule:**  
`map_lines` requires the `account_index` output to be available before it can execute successfully. This dependency is critical to avoid irreversible failures (e.g., `candidate_void`).  

**Applicability:**  
This rule applies when the target deliverable involves mapping original postings to reporting lines (`mapped_rows`), which in turn depends on the `account_index` linking source accounts to supplier records.  

**Observations from Trajectory R16:**  
- The trajectory failed at `map_lines` (step 4) due to an irreversible `candidate_void`, despite `source_rows` and `dictionary_attached` being available.  
- The `account_index` was not created (initially missing), and no tool (e.g., `index_accounts`) was called to generate it.  
- The failure rules out the possibility of executing `map_lines` without `account_index`, confirming this prerequisite.  

**Unresolved Cases:**  
- **Alternative Path:** If `index_accounts` were executed before `map_lines`, would the failure be avoided? This remains untested in this trajectory.  
- **Tool Order:** The sequence of `expand_account`, `load_dictionary`, and `map_lines` may still require additional steps (e.g., `index_accounts`) to meet all prerequisites.  

**Caveat:**  
A single failure does not confirm an "always" rule. Further testing is required to validate if `account_index` is universally mandatory for `map_lines` or if exceptions exist.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**When the target deliverable is `mapped_rows`, the correct processing step is to use `map_lines` after ensuring `account_index` and `dictionary_attached` are available.**  

### Observations:  
1. **Required Output**: The task requires `mapped_rows`, which is explicitly produced by the `map_lines` tool.  
2. **Incorrect Use of `aggregate`**: The trajectory attempted `aggregate` (which produces `store_totals`) but this caused the candidate to be voided. This rules out `aggregate` as a valid step for achieving `mapped_rows`.  
3. **Missing Critical Step**: `map_lines` was never executed in the trajectory, despite `account_index` (produced by `index_accounts`) and `dictionary_attached` (from `load_dictionary`) being available. This suggests an untested possibility that `map_lines` is necessary but not executed in this case.  

### Unresolved Cases:  
- **Alternative Explanations**: The failure could stem from missing prerequisites (e.g., `load_dictionary` not being called), but the starting_stock includes `dictionary_attached`, so this is unlikely.  
- **Tool Order**: The trajectory’s tool order (`index_accounts`, `inspect`, `aggregate`) does not align with the optimal path for `mapped_rows`, which would require `map_lines` after `account_index` and `dictionary_attached`.  

### Applicability:  
This skill applies when the deliverable is `mapped_rows` and `account_index`/`dictionary_attached` are already available. It does **not** apply to tasks requiring `store_totals` (which use `aggregate`).  

### Citation:  
Trajectory R17 demonstrates that using `aggregate` when `mapped_rows` is the target leads to failure, while the absence of `map_lines` confirms its necessity.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill:  
**Rule:** To satisfy a work order requiring `account_expanded`, the `expand_account` tool must be executed before `publish`.  
**Applicability:** This rule applies when the target output explicitly includes `account_expanded` and the available outputs do not yet contain it.  
**Unresolved Cases:** The trajectory in **R18** failed to execute `expand_account`, leaving `account_expanded` ungenerated. This rules out the possibility that period/store expansions alone fulfill the requirement. However, the untested possibility remains: could alternative tools (e.g., `map_lines` or `aggregate`) indirectly produce `account_expanded`? The evidence here excludes this, as `account_expanded` is only produced by `expand_account`.  

### Observations:  
- **R18**’s steps expanded `period` and `store` but omitted `account`, leading to a failed publication.  
- The terminal feedback confirms `account_expanded` was missing, directly invalidating the assumption that period/store expansions alone suffice.  
- The `publish` step’s rejection highlights the necessity of `account_expanded` for submission.  

### Alternative Explanations:  
1. **Missing Tool Use:** The trajectory did not invoke `expand_account`, which is the sole tool producing `account_expanded`.  
2. **Tool Order Dependency:** While independent operations may be reordered, the absence of `expand_account` in the tool sequence directly caused the failure.  
3. **Resource Constraints:** The remaining work units (5) and calls (5) were not exhausted, suggesting the failure was not due to resource limits but incomplete processing.  

This skill emphasizes the criticality of verifying required outputs against available tools and ensuring all necessary expansions are performed before publication.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill:  
**"Expand the account group before indexing accounts to generate the batch index. However, expanding alone is insufficient; the `index_accounts` tool must be used after expansion to produce the required `account_index` output."**  

---

### Observations & Applicability:  
- **Established**: The trajectory shows that expanding the account group (`expand_account`) was performed, but the required output `account_index` was never generated. The premature `publish` step failed because the necessary output was missing.  
- **Untested Possibility**: The sequence `expand_account → index_accounts` might be mandatory for creating `account_index`, but this requires further validation with other trajectories.  
- **Evidence Rules Out**: Relying solely on `expand_account` without `index_accounts` cannot fulfill the deliverable. The `account_index` output depends explicitly on the `index_accounts` tool.  

---

### Alternative Explanations:  
1. **Missing Prerequisite**: The `index_accounts` tool might require additional inputs (e.g., a dictionary or mapped rows) not accounted for in this trajectory.  
2. **Order Dependency**: While `expand_account` is a prerequisite, the exact ordering of tools (e.g., `load_dictionary` before `index_accounts`) could affect success, but this is unresolved in the evidence.  

---

### Skill Constraints:  
- **Applicability**: Valid only when the target output is `account_index` and the starting stock includes `store_expanded`/`period_expanded`.  
- **Unresolved**: Whether `expand_account` is strictly required or if other expansions (e.g., `store_expanded`) could suffice in alternative scenarios.  

**Cited Trajectory**: R19 (failed publication due to missing `account_index`).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Mapping and Aggregation for Source Postings**

**Supported Rules:**  
1. **Index Accounts First:** Begin with `index_accounts` to create the batch index linking source accounts to supplier records. This ensures proper mapping of postings.  
2. **Expand Groups as Needed:** Use `expand_store` and `expand_account` to open required groups (store and account) if their expanded forms are not already present.  
3. **Map Lines to Generate Mapped Rows:** Use `map_lines` to assign reporting lines to original postings, producing `mapped_rows`. This step is critical for downstream aggregation.  
4. **Aggregate Totals for Store-Level Reporting:** Apply `aggregate` to compute totals grouped by store (`store_totals`), which is a required output for the deliverable.  
5. **Publish Only When All Required Outputs Are Ready:** Ensure `source_rows` (the target deliverable) is available before publishing. If `source_rows` are already present in the base worksheet, avoid redundant steps.  

**Applicability:**  
This sequence applies when the target deliverable requires `source_rows` (original postings) and store-level aggregation. It assumes the base worksheet contains the supplier's batch but may lack intermediate outputs like `mapped_rows` or `store_totals`.  

**Unresolved Cases:**  
- **Presence of `source_rows`:** The trajectory shows `source_rows` appearing in step 3, but the initial setup lists it as missing. This discrepancy suggests ambiguity about whether `source_rows` are preloaded or generated via expansions.  
- **Publication Timing:** The publish step was executed before `store_totals` was fully processed (step 5). If `store_totals` is a required output, this could invalidate the deliverable.  

**Alternative Explanations:**  
- **Base Worksheet Containment:** `source_rows` might be implicitly included in the base worksheet, making expansions unnecessary.  
- **Tool Dependency Errors:** The trajectory may have failed due to an incorrect assumption about the availability of `source_rows`, leading to premature publication.  

**Citation:**  
Trajectory ID: `R20` (failed publication). Observations show `source_rows` became available after step 3, but the final submission was rejected, indicating missing dependencies or incorrect output validation.
</trajectory_skill>