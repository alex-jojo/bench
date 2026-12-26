<trajectory_skill id="R01">


### Provisional Skill: Direct Expansion and Publication for Account Handoff  
**Supported Rule**: If the required deliverable is `account_expanded` and the worksheet already contains the supplier's batch (`base_worksheet`), then expanding the account group (`expand_account`) followed by publication (`publish`) suffices to satisfy the work order.  

**Applicability**:  
- **Valid in this case**: Trajectory R01 demonstrates that `expand_account` produces the required `account_expanded` output, and publishing it directly meets the target without needing additional steps like mapping, indexing, or aggregation.  
- **Untested possibilities**: Other work orders requiring intermediate steps (e.g., `map_lines` or `load_dictionary`) might necessitate additional operations. This case does not rule out scenarios where downstream processing (e.g., `aggregate` or `index_accounts`) is required.  

**Observations**:  
- The trajectory achieved success with 2 operations (`expand_account`, `publish`) and 4 total calls, achieving a process score of 1.0.  
- The evidence does not confirm whether omitting steps like `load_dictionary` or `map_lines` would fail in other cases, preserving alternative explanations.  

**Unresolved Cases**:  
- If the required output were not `account_expanded` but another (e.g., `store_totals`), this rule would not apply.  
- The absence of errors in skipping steps like `inspect` or `index_accounts` does not guarantee their irrelevance in other contexts.  

**Caveat**: This rule is provisional and applies only to the specific conditions of this instance. Generalization requires further validation.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Store Expansion for Deliverable  
**Rule**: To achieve the required deliverable (`store_expanded`), explicitly expand the store group. This step is necessary to materialize the store key on records.  
**Applicability**: Valid when the target output is `store_expanded` and the worksheet contains the base batch (`base_worksheet`) and `account_index` (or other prerequisites).  
**Observations**:  
- Trajectory **R02** successfully achieved the deliverable by expanding the store group (`expand_store`) after inspecting the worksheet.  
- Publishing occurred once `store_expanded` was available, confirming it as the critical step.  
- **Untested Possibility**: Expanding other groups (e.g., `account_expanded`) may be unnecessary but does not void the deliverable.  
- **Evidence Rules Out**: Expanding non-target groups (e.g., `account_expanded`) is not required for `store_expanded` and does not improve efficiency.  
**Unresolved Case**: The trajectory included an extra `expand_account` step, which may not be optimal. However, the deliverable was achieved, so this step is not strictly mandatory.  
**Alternative Explanation**: The `expand_account` step might have been a redundant step in this instance but does not conflict with the deliverable.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Period Expansion for Target Output  
**Rule:** When the required output is `period_expanded`, the `expand_period` tool must be applied directly. This step is both necessary and sufficient to satisfy the deliverable, as evidenced by trajectory R03.  

**Applicability:**  
- **Supported by Observations:** In trajectory R03, applying `expand_period` (step 3) produces `period_expanded` in the available outputs, enabling successful publication (step 4). The tool’s description explicitly states it generates `period_expanded`, confirming its role.  
- **Untested Possibilities:** No alternative tools produce `period_expanded` (per tool descriptions), so no other options exist.  

**Unresolved Cases:**  
- **Single-Example Limitation:** While this instance confirms `expand_period` is required, other workflows with different starting conditions (e.g., missing `period_expanded` prerequisites) may require additional steps (e.g., `load_dictionary` or `map_lines`). However, the evidence here rules out other tools for this specific output.  

**Citation:** Trajectory R03 (ID: R03) demonstrates that `expand_period` achieves the required output without dependencies, leading to a successful publication.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: Dictionary Attachment and Publication  
**Rule**: If the required output is `dictionary_attached` and it is not present in `starting_stock`, load the dictionary using `load_dictionary` before publishing. This ensures the worksheet meets the deliverable criteria.  

**Applicability**:  
- **Supported by Trajectory R04**: The initial `starting_stock` lacked `dictionary_attached`, which was required. Loading it via `load_dictionary` (Step 2) made it available, enabling successful publication (Step 4). The terminal outcome confirmed the correct submission.  
- **Untested Possibility**: If `dictionary_attached` were already present in `starting_stock`, this step would be redundant. However, the evidence here rules out such a scenario for this instance.  

**Unresolved Cases**:  
- **Alternative Explanation**: Could additional steps (e.g., expanding groups) be required? The trajectory did not include them, but the task succeeded without them, suggesting they are not mandatory for this specific deliverable.  
- **Work Unit Constraints**: The trajectory used 4 calls (exceeding the minimum of 2), but the task succeeded. This implies that extra inspections (e.g., Step 3) may be optional but do not invalidate the core rule.  

**Caveat**: This rule applies only when `dictionary_attached` is explicitly required and absent. Other workflows may need additional steps depending on the deliverable.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Mapping Lines for Reporting-Line Assignment  
**Supported Rule**: When `account_index` is available and the target deliverable requires assigning reporting lines to original postings (e.g., `mapped_rows`), use the `map_lines` tool directly. This bypasses the need for intermediate expansions (e.g., `period_expanded`) if the required outputs (`mapped_rows`) are already derivable from existing groups.  

**Applicability**:  
- **Valid in this case**: The trajectory successfully used `map_lines` after `load_dictionary` and `expand_period`, producing `mapped_rows` without requiring additional expansions.  
- **Untested possibilities**: Expanding other groups (e.g., `store_expanded`, `account_expanded`) might also enable `map_lines`, but this example does not confirm or refute their necessity.  

**Evidence Rules Out**:  
- Applying `map_lines` without `account_index` (a prerequisite) would fail, as seen in the terminal feedback (e.g., `irreversible_failure` for missing prerequisites).  

**Unresolved Cases**:  
- The example does not test whether `expand_period` is strictly required for `map_lines` to succeed. Alternative workflows (e.g., skipping `expand_period`) may or may not work, but this trajectory does not validate or invalidate them.  

**Caveat**: This rule is specific to the observed case and cannot generalize to all scenarios. Other configurations may require additional steps (e.g., expansions) to satisfy dependencies.  

**Cited Trajectory**: `R05` demonstrates that `map_lines` can produce `mapped_rows` when `account_index` is present, aligning with the required deliverable.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill:  
**"When the starting_stock includes `account_expanded`, `period_expanded`, `store_expanded`, and `base_worksheet`, proceed with `index_accounts`, `load_dictionary`, `map_lines`, and `publish` in sequence. This avoids unnecessary expansions and directly achieves the required `mapped_rows` output."**

---

### Observations & Applicability:  
- **Established**: The trajectory (R06) succeeded by skipping expansion steps (e.g., `expand_account`, `expand_period`, `expand_store`) because the starting_stock already included the expanded groups. This allowed direct use of `index_accounts`, `load_dictionary`, and `map_lines` to generate `mapped_rows` for publication.  
- **Untested Possibility**: If the starting_stock lacks any of the expanded groups (e.g., `account_expanded`), the workflow might require prior expansions. However, this case rules out the need for expansions in scenarios where the expanded groups are pre-supplied.  
- **Alternative Explanations**: The success could also depend on the presence of `source_rows` (required for `map_lines`) and the correct order of operations (e.g., `index_accounts` before `map_lines`).  

---

### Reservations:  
- **Conditional Applicability**: This skill assumes the starting_stock includes all three expanded groups. If any are missing, the workflow may diverge.  
- **No Generalization**: A single success (R06) does not confirm this approach works universally; other trajectories might require expansions.  
- **Prerequisite Dependency**: The sequence relies on `index_accounts` and `load_dictionary` being valid before `map_lines`, which is critical for mapping.  

**Cited Trajectory**: R06 (synthetic, but validates the workflow under given conditions).
</trajectory_skill>

<trajectory_skill id="R07">


### Skill: Sequential Processing for Store Totals  
**Rule:** To produce `store_totals`, the sequence **`load_dictionary` → `map_lines` → `aggregate`** is required. This order ensures prerequisites are met:  
1. **`load_dictionary`** attaches the account dictionary (initially missing).  
2. **`map_lines`** generates `mapped_rows` using the dictionary.  
3. **`aggregate`** uses `mapped_rows` to compute `store_totals`.  

**Observations:**  
- The trajectory succeeds by strictly following this sequence, with each step’s output enabling the next (e.g., `dictionary_attached` → `mapped_rows` → `store_totals`).  
- **Ruled out:** Aggregating before mapping (would lack `mapped_rows`).  
- **Unresolved:** If `dictionary_attached` were already present, could `map_lines` be skipped? This case does not test that scenario.  

**Applicability:** Valid for work orders requiring `store_totals` with missing `dictionary_attached` and `mapped_rows`.  
**Limitation:** Single example does not confirm this sequence is universal; other workflows may vary.  

**Cited:** Trajectory `R07` (success via 4 calls) confirms this sequence works.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill:  
**Expanding account, store, and period groups unlocks source_rows, enabling publication.**  

**Observations:**  
- In trajectory R08, expanding `account`, `store`, and `period` groups (steps 1–3) made `source_rows` available (step 3 observation).  
- Publishing after these expansions succeeded (step 4), confirming `source_rows` met the deliverable requirements.  
- The sequence of expansions is critical: missing any group (e.g., omitting `period`) would leave `source_rows` unavailable, as it depends on all three expansions.  

**Untested Possibilities:**  
- Could other group expansions (e.g., `aggregate`, `map_lines`) also unlock `source_rows`?  
- Might `source_rows` be generated without expansions in different configurations?  

**Evidence Rules Out:**  
- Skipping any of `expand_account`, `expand_store`, or `expand_period` would prevent `source_rows` from appearing, as shown by the trajectory’s dependency chain.  
- A single example (R08) cannot confirm if expansions are always required, but this instance demonstrates their necessity for the observed outcome.  

**Alternative Explanations:**  
- If `source_rows` were pre-existing or generated via another tool (e.g., `map_lines`), the expansions might be redundant. However, the initial `starting_stock` did not include `source_rows`, and `map_lines` produces `mapped_rows`, not `source_rows`. Thus, expansions are the only pathway identified here.  

**Applicability:**  
This rule applies to work orders requiring `source_rows` as a deliverable, where expansions of account, store, and period groups are prerequisites. Unresolved cases include scenarios where `source_rows` might be derived differently (e.g., via direct mapping).
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Account Index Generation via Period Expansion

**Supported Rule**:  
To deliver the `account_index`, expand the **period** group first, then apply `index_accounts`, and publish when the output is available. This sequence ensures the prerequisite data layers are unlocked for mapping.

**Applicability**:  
Valid for work orders requiring `account_index` as the deliverable, where the starting stock includes `account_expanded` and `store_expanded` but lacks `period_expanded`. The trajectory confirms that expanding `period_expanded` enables `index_accounts` to generate the required output.

**Unresolved Cases**:  
- **Alternative Prerequisites**: Other expansions (e.g., `account` or `store`) might be required in different configurations, but this trajectory does not test those scenarios.  
- **Order Dependency**: The sequence of expanding `period` before `index_accounts` is critical here; deviations could fail (e.g., skipping `period_expanded` would leave data inaccessible).  

**Evidence**:  
Trajectory `R09` shows that expanding `period_expanded` (step 2) and then `index_accounts` (step 3) produces `account_index` (step 3 observation), which is then published (step 4). The success confirms this path, but does not rule out other valid sequences in different contexts.  

**Caveat**:  
This rule is provisional and applies only to the observed case. Other workflows may require additional expansions or steps.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**Mapping Requires Dictionary and Group Expansions**  
- **Supported Rule**: To produce `mapped_rows` (required for publication), the dictionary must be loaded (`load_dictionary`), and the outermost group expansions (`expand_store`, `expand_period`) must be completed before invoking `map_lines`.  
- **Applicability**: This sequence is critical in this instance because `map_lines` depends on the dictionary for account-line assignments and requires expanded groups to access source data.  
- **Unresolved Cases**: Other group expansion orders (e.g., `expand_period` before `expand_store`) might work in different configurations, but this trajectory validates the necessity of `load_dictionary` and outermost group expansions.  
- **Evidence**: Trajectory R10 shows `load_dictionary` and `expand_store`/`expand_period` precede `map_lines`, which generates `mapped_rows` (confirmed by `available_outputs` in step 4). Skipping these steps would void the candidate (as per tool constraints).  

**Caveats**:  
- A single example does not confirm this is the only valid sequence.  
- If `dictionary_attached` is already present, `load_dictionary` might be redundant, but this trajectory explicitly includes it.  
- Publication is valid only when `mapped_rows` is available, as observed in step 5.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Expand Store Requires Precondition Compliance**

**Supported Rules:**  
1. **Expand Store Dependency:** The `expand_store` operation must be applied **only after** prerequisite outputs (e.g., `dictionary_attached`, `account_index`) are available. Failure to meet these prerequisites voids the candidate.  
2. **Single-Use Constraint:** Attempting `expand_store` after it has been previously applied (by the supplier or during this order) or when prerequisites are missing results in an irreversible failure.  

**Applicability:**  
- Valid for workflows requiring `store_expanded` as a deliverable.  
- Applicable when `expand_store` is listed in the tool order but fails due to missing prerequisites or prior execution.  

**Unresolved Cases:**  
- **Untested Possibility:** The failure could stem from an unlisted prerequisite (e.g., a nested group expansion).  
- **Ruled Out:** The failure is not due to a missing tool (e.g., `expand_store` is explicitly in the tool list).  

**Observations:**  
- Trajectory `R11` failed at `expand_store` (Step 4), voiding the candidate.  
- Prior steps successfully completed `index_accounts` and `load_dictionary`, suggesting prerequisites were met.  
- The terminal outcome confirms the failure was irreversible, aligning with the "single-use" constraint.  

**Alternative Explanations:**  
- The `expand_store` operation might require an unmentioned prerequisite (e.g., a specific grouping state).  
- The supplier may have already applied `expand_store`, rendering it unusable in this context.  

**Note:** This skill does not establish an "always" rule. Success depends on unobserved conditions or tool-specific constraints.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment as a Prerequisite  

**Supported Rule:**  
The `load_dictionary` tool must be executed **before** any operations that depend on the dictionary (e.g., `map_lines`, `index_accounts`), and its success hinges on the dictionary being available in the starting_stock or supplied via prior steps.  

**Applicability:**  
- **Required for:** Tasks requiring the dictionary (e.g., "Dictionary handoff" in this case).  
- **Order Dependency:** Must precede expansions (`expand_store`, `expand_period`) if those steps require dictionary-linked data.  
- **Failure Condition:** If the dictionary is absent from starting_stock or not supplied, `load_dictionary` will fail irreversibly, voiding the candidate.  

**Observations from Trajectory R12:**  
- The `load_dictionary` step failed with a `candidate_void` error, confirming that the dictionary was **not available** at the time of execution.  
- The starting_stock did not include the dictionary, and no prior tool (e.g., `index_accounts`) could have supplied it.  
- The failure invalidated the entire workflow, as the required output `dictionary_attached` was never achieved.  

**Unresolved Cases:**  
- **Alternative Explanation:** The dictionary might have been implicitly available via a missing tool (e.g., `index_accounts`), but the trajectory does not include such steps.  
- **Untested Possibility:** If the dictionary were supplied via a different tool (e.g., `map_lines`), could it be attached later? The evidence rules this out, as `load_dictionary` is explicitly required to attach the dictionary.  

**Conclusion:**  
The skill highlights that `load_dictionary` is critical but conditional on the dictionary's availability. Its failure in this case demonstrates that missing prerequisites can irreversibly block the workflow. Future tasks must verify the dictionary's presence before invoking this tool.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Period Expansion Prerequisites  
**Supported Rule:** Expanding the period group (`expand_period`) requires the presence of `source_rows` or a prior mapping step (`map_lines`) to materialize the period key.  
**Applicability:** This rule applies when the worksheet lacks `source_rows` or unprocessed postings, as seen in trajectory R13.  
**Unresolved Cases:** The failure in R13 rules out direct `expand_period` use without prerequisites, but alternative paths (e.g., `map_lines` before `expand_period`) remain untested.  
**Observations:**  
- Trajectory R13 failed at `expand_period` due to missing `source_rows` (initially missing outputs included `source_rows`).  
- The sequence `inspect → expand_account → inspect → expand_period` highlights that expanding period without prior data mapping or source rows invalidates the candidate.  
- No evidence confirms or denies the necessity of `load_dictionary` or `map_lines` in this specific case.  

**Caveat:** A single failure does not confirm a universal rule; alternative workflows (e.g., loading the dictionary first) might succeed.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Avoid Redundant Indexing and Check Prerequisites

**Supported Rules:**  
1. **Prerequisite Check:** Before applying `index_accounts`, verify that the `account_index` is not already present in `starting_stock` or previously generated outputs. Redundant indexing may void the candidate due to prior supplier processing.  
2. **Order Dependency:** Expand account groups (`expand_account`) before indexing to ensure compatibility, but only if `account_index` is not already available.  
3. **Void Risk:** Operations like `index_accounts` may irreversibly void the candidate if applied after supplier-provided outputs or redundant steps.  

**Applicability:**  
This rule applies when the `account_index` is explicitly listed in `starting_stock` or appears in `available_outputs` before `index_accounts` is attempted. It is critical in scenarios where the supplier has already fulfilled parts of the workflow.  

**Unresolved Cases:**  
- **Alternative Prerequisite:** If `dictionary_attached` is required for `index_accounts` (not observed here), its absence could also trigger a failure. This trajectory does not confirm this dependency.  
- **Tool Order Flexibility:** The failure here does not definitively rule out using `index_accounts` in other orders where `account_index` is not pre-existing.  

**Cited Evidence:**  
- Trajectory R14: Attempting `index_accounts` after `expand_account` voided the candidate, suggesting redundancy or prior supplier processing.  
- Observations: `account_index` was in `starting_stock`, implying it was already provided, making `index_accounts` redundant.  

**Note:** This skill is derived from a single trajectory and cannot establish universal rules. Other workflows may require `index_accounts` if `account_index` is not pre-supplied.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Ordered Prerequisite Dependency in Financial Processing**

**Supported Rules:**  
1. **Load Dictionary First:** Attaching the account dictionary (`load_dictionary`) is a prerequisite for mapping lines (`map_lines`) and must precede it.  
   - *Applicability:* Valid in trajectories where `map_lines` fails without `dictionary_attached`.  
   - *Unresolved:* Requires confirmation if `dictionary_attached` alone is sufficient or if additional steps (e.g., `expand_period`) are needed.  

2. **Aggregate Requires Mapped Rows:** Producing `store_totals` via `aggregate` depends on `mapped_rows`, which is derived from `map_lines`.  
   - *Applicability:* Demonstrated in the failed trajectory (Step 4: `map_lines` voided the candidate).  
   - *Unresolved:* If `source_rows` or `period_expanded` are missing, `map_lines` fails, blocking `aggregate`.  

3. **Voided Candidates Cannot Resume:** Once a tool (e.g., `map_lines`) voids the candidate, the order ends irreversibly.  
   - *Applicability:* Confirmed by `terminal.task_success: false` and `work_order_ended: true` in trajectory R15.  
   - *Unresolved:* No alternative steps exist to recover from a voided candidate.  

**Distinguished Possibilities:**  
- **Tested:** `load_dictionary` is safe and necessary (Step 2 succeeded).  
- **Ruled Out:** Attempting `map_lines` without `source_rows` or `period_expanded` (initially missing) causes failure (Step 4).  

**Preserved Alternatives:**  
- `expand_period` or `expand_account` might resolve missing prerequisites before `map_lines`.  
- `aggregate` could succeed if `mapped_rows` is available, but this trajectory did not attempt it.  

**Citation:** Trajectory R15 (Step 4) demonstrates that missing prerequisites (e.g., `source_rows`) void the candidate, while `load_dictionary` alone is insufficient for final output.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill:  
**Load the account dictionary (`load_dictionary`) before mapping lines (`map_lines`) to ensure prerequisite data availability.**  

#### Observations:  
1. **Dependency Failure**: The trajectory failed at `map_lines` (step 4), which required the `dictionary_attached` output. This output was not present in the worksheet at the time of the failed action.  
2. **Missing Prerequisite**: The `load_dictionary` tool, which produces `dictionary_attached`, was not executed in the trajectory. This aligns with the tool's description of attaching the account dictionary, a logical prerequisite for mapping lines.  
3. **Voided Candidate**: The failure of `map_lines` triggered a candidate void, ending the order. This confirms that missing `dictionary_attached` directly caused the failure.  

#### Untested Possibility:  
- **Alternative Prerequisite**: Could `map_lines` have failed due to another missing output (e.g., `account_index` or `source_rows`)?  
  - **Evidence Rules Out**: `source_rows` was available (added via `expand_period` in step 2), and `account_index` was already produced (step 3). Thus, the failure was likely due to the absence of `dictionary_attached`.  

#### Applicability:  
- **Rule**: If `map_lines` is required, ensure `load_dictionary` is executed first.  
- **Unresolved**: This rule applies to cases where `map_lines` depends on the dictionary, but it does not preclude other dependencies (e.g., `account_index`).  

#### Citation:  
- Trajectory **R16** (step 4) demonstrates the failure of `map_lines` without `dictionary_attached`, validating the necessity of `load_dictionary` as a prerequisite.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**Loading the dictionary is a prerequisite for mapping lines, but aggregate is not required for this task.**  

### Observations:  
1. **Required Output**: The task requires `mapped_rows`, which is produced by `map_lines`.  
2. **Successful Step**: `load_dictionary` was applied successfully (step 2), attaching the dictionary to the worksheet. This is a necessary prerequisite for `map_lines` to assign reporting lines.  
3. **Failed Step**: `aggregate` was attempted (step 4), but it voided the candidate. This rules out using `aggregate` here, as it produces `store_totals` (unrelated to the required `mapped_rows`).  
4. **Missing Step**: `map_lines` was never called, which is critical for fulfilling the deliverable.  

### Distinguished Cases:  
- **Unsupported (Ruled Out)**: Using `aggregate` in this context fails because it does not contribute to the required `mapped_rows` output.  
- **Untested Possibility**: Whether expanding groups (e.g., `expand_account`, `expand_period`) is needed. The trajectory does not test this, as the starting_stock already includes expanded groups.  

### Applicability:  
This skill applies when the deliverable requires `mapped_rows` and the dictionary is not yet attached. It does **not** apply to tasks requiring `store_totals` or other outputs.  

### Reservations:  
A single trajectory cannot confirm if expanding groups is always unnecessary. Alternative explanations (e.g., missing prerequisites for `map_lines`) remain possible but are not tested here.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Period Expansion Precedence**
**Supported Rule:**  
When the required deliverable includes `period_expanded`, the `expand_period` tool must be executed **before** the `publish` tool. This ensures the worksheet meets the target state of having the period key materialized.  

**Applicability:**  
This rule applies to work orders requiring `period_expanded` as a deliverable. It is triggered when the `publish` tool is attempted without confirming `period_expanded` is in `available_outputs`.  

**Observations:**  
- In trajectory **R18**, the `publish` step failed because `period_expanded` was not generated (steps 1–4 omitted `expand_period`).  
- The `expand_account` and `expand_store` steps were performed, but they are unrelated to the required `period_expanded` output.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_period` be deferred until after other operations (e.g., `map_lines` or `aggregate`) if the deliverable only required `store_expanded` or `mapped_rows`?  
- **Ruled Out:** Publishing without `period_expanded` directly violates the deliverable requirement, as evidenced by the rejected submission in R18.  

**Alternative Explanations:**  
- The order of expansions (`expand_account`, `expand_store`, `expand_period`) may not be strictly sequential, but the critical dependency here is ensuring `period_expanded` is available before publication.  
- The `inspect` tool could have identified missing outputs (e.g., `period_expanded`) earlier, but the trajectory did not use it post-expansion.  

**Caveat:** This rule is **not universal**—it applies only to deliverables explicitly requiring `period_expanded`. A single failure (R18) does not establish a "never" rule for other contexts.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment as a Prerequisite for Publication

**Supported Rule:**  
Before publishing, the `load_dictionary` tool must be applied to attach the account dictionary, as the required output `dictionary_attached` is explicitly mandated by the work order.  

**Applicability:**  
This rule applies when the target deliverable requires `dictionary_attached` (e.g., "Dictionary handoff" work orders) and the initial `starting_stock` does not include this output. The evidence from trajectory R19 confirms that omitting `load_dictionary` leads to a failed publication.  

**Unresolved Case:**  
If `dictionary_attached` is already present in `starting_stock` (e.g., via supplier-provided data), this rule does not apply. The trajectory does not address this scenario, so alternative explanations (e.g., preloaded dictionaries) remain possible.  

**Evidence:**  
- Trajectory R19 failed publication due to missing `dictionary_attached` (terminal `task_success`: false).  
- `load_dictionary` was not called in the sequence, despite `dictionary_attached` being a required output.  
- The tool `load_dictionary` produces `dictionary_attached`, making it the sole candidate for fulfilling the requirement.  

**Excluded Possibility:**  
The evidence rules out the possibility that `dictionary_attached` could be generated through an unlisted tool or process in this instance. The trajectory’s failure confirms that `load_dictionary` is the necessary step.  

**Caveat:**  
A single trajectory cannot establish an absolute rule. If `dictionary_attached` is already present in `starting_stock`, this rule would not apply, and publication could proceed without `load_dictionary`.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Early Publication of Source Rows**

**Supported Rules:**  
1. **Load the dictionary** (`load_dictionary`) is a prerequisite for subsequent operations.  
2. **Expand store and period groups** (`expand_store`, `expand_period`) are required to unlock `source_rows`.  
3. **Publishing `source_rows`** is valid after `expand_store` and `expand_period` if the deliverable is met.  

**Applicability:**  
- This applies when the target deliverable is `source_rows` and the required grouping keys (store, period) are explicitly needed.  
- The `source_rows` output becomes available after expanding the outermost groups (`store_expanded`, `period_expanded`).  

**Unresolved Cases:**  
- **Untested possibility:** Whether `map_lines` or `aggregate` is required for `source_rows` in other contexts.  
- **Evidence rules out:** Using `map_lines` or `aggregate` in this instance, as they were unnecessary for the rejected publication.  

**Observations:**  
- Trajectory `R20` shows `source_rows` becomes available after `expand_period` (step 3), but publication was rejected due to subsequent steps (`map_lines`, `aggregate`).  
- The terminal outcome indicates the deliverable was not fully met, suggesting `source_rows` alone may not suffice without additional processing, but this is unconfirmed.  

**Alternative Explanations:**  
- The rejection might stem from missing prerequisites (e.g., `dictionary_attached` not being used before `expand_store`/`expand_period`).  
- The `source_rows` might require further mapping or aggregation, but this is not validated in the trajectory.  

**Key Takeaway:**  
Directly publishing `source_rows` after loading the dictionary and expanding store/period groups is a viable strategy, but additional steps may be required in other scenarios.
</trajectory_skill>