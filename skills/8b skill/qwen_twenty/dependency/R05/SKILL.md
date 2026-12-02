<trajectory_skill id="R01">


### Provisional Skill: Direct Expansion for Account Handoff  
**Supported Rule**: If the required output is `account_expanded` and the base worksheet is available, expand the account group directly and publish. This sequence avoids unnecessary steps (e.g., loading dictionaries or mapping lines) when the task only requires materializing source account codes.  

**Applicability**:  
- **Valid in this case**: Trajectory `R01` achieved success by expanding the account group (`expand_account`) and publishing immediately, bypassing intermediate steps. The required output `account_expanded` was produced and accepted as the deliverable.  
- **Unresolved cases**: If additional outputs (e.g., `mapped_rows`, `store_totals`) were required, this approach would fail. However, the evidence here rules out such dependencies for this specific task.  

**Untested Possibility**:  
- **Alternative path**: Could other tools (e.g., `load_dictionary`, `map_lines`) be required in different configurations? The evidence does not confirm or deny this, as the task succeeded without them.  

**Observation**:  
- The terminal outcome (`task_success`: `true`) confirms that `account_expanded` alone satisfies the deliverable. This establishes that direct expansion is sufficient in this context, though not universally.
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: Period Expansion Requires Account Expansion as a Prerequisite  
**Applicability**: When the target output is `period_expanded`, the trajectory demonstrates that `expand_account` must be executed before `expand_period` to satisfy the deliverable. This sequence was critical for the successful publication in the observed case.  

**Observations**:  
- The trajectory successfully achieved the required output `period_expanded` after first executing `expand_account` (step 2) and then `expand_period` (step 3).  
- The `expand_account` step was necessary to materialize the `account_expanded` output, which may be a hidden prerequisite for the period expansion process.  
- The publication (step 4) was accepted, confirming that both `account_expanded` and `period_expanded` were required for the deliverable.  

**Untested Possibilities**:  
- Could `expand_period` be executed without `expand_account` in other contexts? The evidence does not rule this out, but the observed trajectory explicitly requires `expand_account` first.  
- Might alternative sequences (e.g., `expand_store` before `expand_account`) also work? The evidence does not address this, so it remains unresolved.  

**Rule**:  
If the target output is `period_expanded`, then `expand_account` must be performed first, followed by `expand_period`, and finally `publish`. This sequence was validated in the trajectory but cannot be generalized as an absolute rule without further testing.  

**Citation**: Trajectory `R02` (ID: R02) confirms this sequence works for the given conditions.
</trajectory_skill>

<trajectory_skill id="R03">


### Skill: Expand Store for Store Key Materialization  
**Supported Rule**: When the target output is `store_expanded`, expanding the store group (`expand_store`) is required to materialize the store key. This step directly produces the necessary output (`store_expanded`) and is validated by the trajectory's successful publication.  

**Applicability**: This rule applies specifically to work orders requiring `store_expanded` as the deliverable. It assumes the initial worksheet contains the supplier's batch and no prior expansion of store groups.  

**Unresolved Cases**:  
- **Alternative Paths**: The trajectory does not test whether other operations (e.g., `aggregate`, `map_lines`) could indirectly produce `store_expanded`.  
- **Dependencies**: The success of `expand_store` relies on the absence of prior expansions (as confirmed by the initially missing outputs). If a store group was already expanded, this step would be redundant or void.  

**Evidence**:  
- **Trajectory R03** confirms that `expand_store` (step 3) generates `store_expanded`, enabling publication.  
- **Excluded Possibility**: The trajectory rules out using `aggregate` or `map_lines` as the sole path to `store_expanded`, as these steps did not produce the required output.  

**Limitation**: This rule is derived from a single instance and cannot generalize to all scenarios. Other work orders may require additional steps or different dependencies.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Dictionary Attachment Requirement  
**Rule**: If the required output is `dictionary_attached` and it is not present in the starting_stock, use the `load_dictionary` tool to attach the dictionary. This step is necessary to satisfy the deliverable before publication.  

**Observations**:  
- In trajectory **R04**, the initial `starting_stock` lacked `dictionary_attached`, necessitating `load_dictionary` (step 2). After attaching it, the worksheet met the required output, enabling successful publication (step 4).  
- The `inspect` step confirmed the dictionary’s absence initially and its presence afterward, validating the tool’s effectiveness.  

**Untested Possibility**:  
- If `dictionary_attached` were already present in starting_stock, `load_dictionary` might be redundant. However, this scenario is not tested in the provided trajectory.  

**Evidence Rules Out**:  
- Attempting to publish without `dictionary_attached` (e.g., skipping `load_dictionary`) would fail, as seen in the trajectory’s dependency chain.  

**Alternative Explanations**:  
- Other tools (e.g., `index_accounts`, `expand_*`) might be required in different workflows, but this instance only necessitates `load_dictionary` for the specified deliverable.  

**Applicability**:  
Valid for work orders requiring `dictionary_attached` as the sole deliverable. Not generalizable to cases with additional outputs or steps.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **"Load Dictionary, Expand Store, Map Lines, and Publish"**

**Supported Rules:**  
1. **Dictionary Attachment:** `load_dictionary` must precede mapping operations to ensure account definitions are available.  
2. **Store Expansion:** `expand_store` is required to unlock `source_rows` and enable `map_lines` for reporting line assignment.  
3. **Mapping Dependency:** `map_lines` depends on `dictionary_attached` and `source_rows` (from `expand_store`), producing `mapped_rows` as the required deliverable.  
4. **Publication Timing:** `publish` is valid only after `mapped_rows` is generated and all prerequisites (e.g., expansions, indexing) are complete.  

**Applicability:**  
This sequence applies to work orders requiring reporting-line detail where `mapped_rows` is the target output, and the starting stock includes `base_worksheet`, `account_expanded`, `period_expanded`, and `account_index`.  

**Unresolved Cases:**  
- **Alternative Expansions:** Expanding `account` or `period` groups (instead of `store`) might also unlock `source_rows`, but this trajectory rules out such alternatives as unnecessary for the deliverable.  
- **Indexing Necessity:** `index_accounts` is not used here, but its absence does not invalidate the workflow since `account_expanded` and `account_index` are already provided in starting stock.  

**Evidence-Ruled Out:**  
- Skipping `load_dictionary` would void the candidate (as seen in tool constraints).  
- Publishing before `mapped_rows` is generated would fail (terminal feedback confirms publication occurs only after mapped rows are available).  

**Trajectory Reference:**  
Trajectory `R05` demonstrates this skill with 4 calls, achieving optimal efficiency (`minimum_total_calls` = 4). The process score of 1.0 confirms correctness.  

**Note:** This skill is context-specific to the "Reporting-line detail" deliverable and assumes starting stock includes critical preprocessed outputs. Variations may require adjustments based on available_outputs.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill:  
**"To produce `mapped_rows` for reporting-line detail, first index accounts (`index_accounts`), load the dictionary (`load_dictionary`), then map lines (`map_lines`), and finally publish. This sequence ensures required outputs (`account_index`, `dictionary_attached`, `mapped_rows`) are available for publication."**

---

### Observations & Rules:  
1. **Applicability**:  
   - The trajectory confirms that `index_accounts` and `load_dictionary` are prerequisites for `map_lines`, as their outputs (`account_index`, `dictionary_attached`) are explicitly required for mapping.  
   - `map_lines` directly produces `mapped_rows`, the target deliverable.  
   - Publication (`publish`) is valid only after `mapped_rows` is available.  

2. **Evidence Rules Out**:  
   - Skipping `index_accounts` or `load_dictionary` would void the candidate (per tool constraints), as these outputs are mandatory for `map_lines`.  
   - Alternative steps (e.g., aggregating before mapping) are unnecessary here, as the deliverable does not require `store_totals` or `aggregate`.  

3. **Unresolved Cases**:  
   - If `account_expanded` or `store_expanded` were required for mapping (e.g., in a different task), additional steps might be needed. However, this trajectory does not test such dependencies.  
   - A failed publication in another context could stem from missing outputs (e.g., `mapped_rows` not generated), but this case confirms successful completion.  

---

### Citation:  
- **Trajectory R06** demonstrates the optimal 4-step sequence (`index_accounts` → `load_dictionary` → `map_lines` → `publish`) with no voided candidates, accepted publication, and minimal calls.  
- The terminal success confirms that this sequence is valid for the stated deliverable.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Sequential Processing for Store Totals Delivery  
**Supported Rules:**  
1. **Dictionary Attachment First:** `load_dictionary` must precede `map_lines` to ensure the account dictionary is available for mapping.  
2. **Mapping Before Aggregation:** `map_lines` (producing `mapped_rows`) is a prerequisite for `aggregate` to generate `store_totals`.  
3. **Final Publication:** `publish` requires all prior steps to complete, including `store_totals`, and is triggered once the deliverable is ready.  

**Applicability:**  
This sequence applies to work orders requiring `store_totals` as the deliverable, with starting stock including `source_rows`, `account_expanded`, `period_expanded`, and `store_expanded`. The order of operations is critical to avoid voiding the candidate (e.g., missing prerequisites like `mapped_rows` before `aggregate`).  

**Unresolved Cases:**  
- **Alternative Outputs:** If `store_totals` is not required, other tools (e.g., `expand_store`) might be relevant, but this trajectory does not test such scenarios.  
- **Resource Constraints:** The efficiency of this sequence assumes sufficient work units (7+), as steps like `aggregate` and `publish` consume units.  

**Citations:**  
- **Trajectory R07** confirms success with `load_dictionary → map_lines → aggregate → publish` (4 calls, 100% efficiency).  
- **Observations** rule out skipping `map_lines` (e.g., attempting `aggregate` without `mapped_rows` would void the candidate).  

**Note:** This skill is context-specific to the "Store close schedule" task and does not generalize to all work orders.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill:  
**Rule**: When the target deliverable requires period, store, and source account details, expanding the `account`, `period`, and `store` groups in sequence (before publishing) is necessary to unlock the `source_rows` output.  

**Applicability**:  
- **Supported by Trajectory R08**: Expanding `account`, `period`, and `store` groups sequentially enabled `source_rows` to appear in `available_outputs`, allowing successful publication.  
- **Observations**:  
  - After `expand_account` (Step 1), `account_expanded` was available.  
  - After `expand_period` (Step 2), `period_expanded` was available.  
  - After `expand_store` (Step 3), `source_rows` was unlocked, enabling publication (Step 4).  
- **Ruled Out**:  
  - Skipping any of the three expansions (e.g., omitting `expand_store`) would leave `source_rows` missing, as evidenced by the initially missing outputs listed in the trajectory.  
- **Unresolved Cases**:  
  - Alternative sequences (e.g., expanding `store` before `account`) might also work, but this trajectory’s success does not confirm or deny such possibilities.  
  - The necessity of all three expansions depends on the target’s requirement for period, store, and source account data, which may vary across instances.  

**Caveat**: This rule is provisional and applies only to cases matching the conditions of Trajectory R08. Single examples cannot establish universal rules.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: **Account Index Dependency Chain**

**Supported Rule:**  
To produce the `account_index`, the `expand_store` tool must be executed first to unlock `source_rows`, which is a prerequisite for `index_accounts`. This sequence ensures the necessary data is available for mapping source accounts to supplier records.

**Applicability:**  
This rule applies when the target deliverable is `account_index` and `source_rows` is initially missing. The trajectory demonstrates that `expand_store` generates `source_rows`, enabling `index_accounts` to proceed. However, this does not preclude scenarios where other expansions (e.g., `expand_account` or `expand_period`) might also be required, depending on the worksheet's state.

**Unresolved Cases:**  
- **Alternative Paths:** Other trajectories might require different expansions (e.g., `expand_account` first) if `source_rows` is derived from account-level data.  
- **Missing Prerequisites:** If `source_rows` is already present, `expand_store` may be unnecessary, though the evidence here does not confirm this.  

**Citation:**  
Trajectory `R09` (synthetic) shows `expand_store` unlocking `source_rows` before `index_accounts` generates `account_index`. The terminal success confirms this sequence works for the stated deliverable.  

**Note:** This skill is context-specific to the `account_index` target and does not generalize to all deliverables or worksheet configurations.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill: Sequential Expansion and Mapping for Reporting-Line Assignment  
**Supported Rules**:  
1. **Period Expansion First**: Expand the period group (`expand_period`) before loading the dictionary or expanding other groups. This ensures the outermost group is opened first, aligning with the "outermost remaining group" rule.  
2. **Dictionary Attachment**: Load the account dictionary (`load_dictionary`) after period expansion but before store expansion. The dictionary is a prerequisite for mapping lines (`map_lines`).  
3. **Store Expansion Dependency**: Expand the store group (`expand_store`) after period expansion and dictionary loading. This sequence ensures all necessary grouping structures are active for subsequent operations.  
4. **Mapping as Final Step**: Use `map_lines` after all expansions and dictionary loading to assign reporting lines. This step produces `mapped_rows`, the required deliverable.  
5. **Publish Last**: Finalize with `publish` once `mapped_rows` is available, as publication ends the order.  

**Applicability**:  
- Valid for workflows requiring grouping expansions (period, store) and dictionary attachment before mapping.  
- Assumes the target deliverable is `mapped_rows` and the starting stock includes `base_worksheet`, `account_expanded`, and `account_index`.  

**Unresolved Cases**:  
- **Order of Period/Store Expansion**: While this trajectory expands period first, alternative sequences (e.g., store first) might work if the outermost group rule allows.  
- **Dictionary Prerequisites**: If the dictionary is not required, `map_lines` could bypass it, but this trajectory rules out such a scenario.  

**Cited Evidence**:  
- Trajectory R10 successfully used `expand_period` → `load_dictionary` → `expand_store` → `map_lines` → `publish` (steps 1–5).  
- Observations confirm `mapped_rows` was produced and accepted via publication.  
- No irreversible failures, indicating dependencies were met.  

**Alternative Explanations**:  
- If the dictionary were already attached, `load_dictionary` could be omitted, but this trajectory’s success rules out that possibility.  
- Skipping store expansion might fail due to missing grouping structures required for mapping.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Order of Operations for Group Expansion**

**Supported Rules:**  
1. **Dependency Precedence:** Expanding a group (e.g., `period_expanded`) requires prior completion of mapping operations (e.g., `map_lines` producing `mapped_rows`) to ensure required outputs are available.  
2. **Irreversible Failure:** Attempting to expand a group without prerequisites (e.g., missing `mapped_rows`) results in a voided candidate and terminates the order.  

**Applicability:**  
- **Rules 1 and 2** apply when the target output involves expanding a group (e.g., `period_expanded`, `store_expanded`).  
- These rules are validated by the failure of `expand_period` in trajectory R11, which lacked `mapped_rows` (a prerequisite for expansion).  

**Unresolved Cases:**  
- **Alternative Dependency Chains:** The trajectory may have failed due to missing outputs beyond `mapped_rows` (e.g., `source_rows` or `account_index`), but evidence only confirms the absence of `mapped_rows`.  
- **Tool-Specific Constraints:** The failure could stem from tool-specific constraints (e.g., `expand_period` requiring a specific state of the worksheet not explicitly documented).  

**Citations:**  
- **Trajectory R11** (step 4): `expand_period` failed with `candidate_void`, confirming that missing prerequisites (likely `mapped_rows`) invalidate the operation.  
- **Observation:** The initial missing outputs included `source_rows`, `mapped_rows`, and others, suggesting a dependency chain not fully addressed in the trajectory.  

**Note:** This skill does not establish an "always" rule but highlights a critical dependency pattern observed in this instance.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Dependency  
**Rule**: The `load_dictionary` tool requires the account dictionary to be explicitly supplied or available in the worksheet prior to invocation. If the dictionary is absent, the operation fails irreversibly.  
**Applicability**: This rule applies when the target output is `dictionary_attached` and the `load_dictionary` tool is used.  
**Observations**:  
- The trajectory shows `load_dictionary` failed with `candidate_void` due to missing prerequisites (dictionary not in starting_stock).  
- The starting_stock only included `base_worksheet` and `account_expanded`, excluding the dictionary.  
**Untested Possibility**: The dictionary might have been expected to be implicitly available via another step (e.g., `index_accounts`), but the evidence rules this out as no such dependency is documented.  
**Alternative Explanation**: The failure could stem from an unlisted prerequisite (e.g., a missing tool or data source), but the trajectory confirms the dictionary’s absence as the direct cause.  
**Citation**: Trajectory `R12` (step 4), terminal failure due to irreversible voiding.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: **Order of Group Expansion Affects Validity**

**Supported Rules:**  
- Expanding the **store group** must precede expansions of other groups (e.g., `expand_account`, `expand_period`) to avoid irreversible failures.  
- Attempting to expand the **store group** after other groups (e.g., `expand_account`) may void the candidate, as observed in trajectory **R13**.  

**Applicability:**  
This rule applies when the target output is `store_expanded` and the worksheet contains a `base_worksheet` and `account_index` as starting outputs. It is critical to prioritize `expand_store` before other expansions to ensure the candidate remains valid.  

**Unresolved Cases:**  
- The failure in **R13** does not definitively rule out alternative sequences (e.g., expanding `period` first).  
- The exact prerequisites for `expand_store` (e.g., whether `dictionary_attached` or `map_lines` must be completed first) remain untested in this context.  

**Citation:**  
Trajectory **R13** demonstrates that expanding `store` after `account` leads to a void, confirming the necessity of prioritizing `expand_store` in such workflows.  

**Alternative Explanations:**  
- If `expand_period` is performed before `expand_store`, the outcome might differ.  
- Missing prerequisites (e.g., `dictionary_attached`) could also invalidate `expand_store`, but this was not tested in the provided evidence.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Avoid Redundant Single-Use Operations  
**Rule:** If an output (e.g., `account_index`) is already present in `available_outputs` from `starting_stock` or prior steps, skip operations that produce it (e.g., `index_accounts`) to prevent voiding the candidate.  
**Applicability:** Valid when `available_outputs` includes the target output of the operation (e.g., `account_index` exists before calling `index_accounts`).  
**Unresolved Cases:** Operations with implicit prerequisites (e.g., `map_lines` requiring `dictionary_attached`) may also risk voiding if dependencies are unmet, but this requires further evidence.  
**Evidence:** Trajectory R14 failed when `index_accounts` was applied after `account_index` was already in `starting_stock`, voiding the candidate. This rules out reusing `index_accounts` in such cases.  
**Alternative:** If `account_index` is missing, `index_accounts` must be used, but only once.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill:  
**`map_lines requires source_rows as a prerequisite`**  

**Observations:**  
- In trajectory **R15**, the step `map_lines` failed with a candidate void due to missing prerequisites. The initial setup did not include `source_rows` in `starting_stock`, and it was listed as an initially missing output.  
- The failure confirms that `map_lines` cannot execute without `source_rows`, as its prerequisite is unmet.  

**Untested Possibility vs. Rules Out:**  
- **Untested possibility:** Perhaps `source_rows` could be derived from another tool (e.g., `base_worksheet`), but the evidence does not confirm this.  
- **Rules out:** The failure in R15 definitively shows that `map_lines` cannot proceed without `source_rows` being explicitly available.  

**Applicability:**  
This rule applies when `map_lines` is used in workflows requiring `source_rows`. If `source_rows` are absent, the operation will fail, as observed in R15.  

**Alternative Explanations:**  
- The `base_worksheet` might implicitly contain `source_rows`, but this is not explicitly stated in the tool descriptions or initial setup.  
- Other tools (e.g., `expand_store`) might indirectly generate `source_rows`, but no evidence supports this in the provided trajectory.  

**Citation:**  
Trajectory **R15** (step 4) demonstrates that `map_lines` fails without `source_rows`, establishing the dependency.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill:  
**"Load the dictionary (`load_dictionary`) before using `map_lines` to avoid candidate voids. This is necessary as the absence of the dictionary leads to failure in mapping lines."**  

### Observations:  
- **Supported Rule**: The trajectory shows that calling `map_lines` without first attaching the dictionary (`dictionary_attached`) caused a candidate void, ending the task. This rules out the possibility of successfully using `map_lines` without `load_dictionary`.  
- **Unresolved Cases**: While the failure here suggests a dependency, other scenarios might involve additional prerequisites (e.g., `source_rows` or `account_index`), but the evidence here explicitly links the failure to the missing dictionary.  
- **Alternative Explanations**: The failure could also stem from incomplete data (e.g., missing `source_rows`), but the `expand_store` step already generated `source_rows`, making the dictionary the more direct cause.  

### Applicability:  
This rule applies when `map_lines` is required, ensuring `load_dictionary` is executed first. It does not preclude other dependencies but highlights the critical role of the dictionary in this case.  

### Citation:  
Trajectory **R16** (step 4) demonstrates that omitting `load_dictionary` before `map_lines` results in a candidate void, confirming the necessity of the dictionary for successful mapping.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Mapping Requires Dictionary Attachment and Excluded Aggregation**

**Supported Rules:**  
1. **`map_lines` is necessary for producing `mapped_rows`** when the target is "Reporting-line detail." This is confirmed by the required output (`mapped_rows`) and the tool's description.  
2. **`aggregate` is inapplicable here** because the terminal outcome voided its use (step 4), and the task does not require grouping keys (no mention of totals or aggregation in the work order).  

**Applicability:**  
- Use `map_lines` **only after** `load_dictionary` (step 2) and **before** `publish` to fulfill the "assign reporting lines" requirement.  
- Avoid `aggregate` in this context, as it fails when prerequisites for `mapped_rows` are incomplete (e.g., missing `mapped_rows` as a prerequisite for `store_totals`).  

**Unresolved Cases:**  
- **Untested possibility:** Could `expand_*` tools (e.g., `expand_store`) be required before `map_lines`? The trajectory does not confirm this, as the failed `aggregate` step suggests other dependencies (e.g., `store_expanded`) may already be present in `starting_stock`.  
- **Evidence rules out:** Using `aggregate` for this task, as it voids the candidate and ends the order prematurely.  

**Citation:**  
Trajectory `R17` shows `aggregate` fails (step 4), while `load_dictionary` succeeds (step 2). The required output `mapped_rows` is never produced, implying `map_lines` was omitted. This establishes that `map_lines` is critical and `aggregate` is irrelevant here.
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Store Expansion Requirement for Publication  
**Supported Rule**: Before publishing, ensure `store_expanded` is available by executing `expand_store` if the required output is `store_expanded`.  
**Applicability**: This rule applies when the target deliverable explicitly requires `store_expanded` (e.g., "Hand off the worksheet with the store key materialized").  
**Unresolved Case**: If the required output is not `store_expanded` (e.g., `store_totals`), alternative steps like `aggregate` or `map_lines` may be needed, but this trajectory does not cover such scenarios.  
**Evidence**: Trajectory R18 failed publication because `store_expanded` was missing (initially_missing_outputs included it). The `expand_store` step was omitted, proving it is necessary for the deliverable.  
**Alternative Explanation**: The order of expansions (account/period/store) might matter in other configurations, but this case confirms `store_expanded` is a prerequisite for publication.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Ensure Required Outputs Are Completed Before Publishing**

**Supported Rules:**  
1. **Publication Dependency:** Publishing is only valid if all required outputs (e.g., `dictionary_attached`) are present on the worksheet.  
   - *Applicability:* Directly inferred from trajectory R19, where premature publication failed due to missing `dictionary_attached`.  
   - *Unresolved Cases:* If multiple outputs are required, the order of completing them may vary, but all must be present before publication.  

2. **Single-Use Processing:** Applying an operation (e.g., `load_dictionary`) after it has been performed by the supplier or during the order voids the candidate.  
   - *Applicability:* Observed in R19, where `expand_store` was used once and could not be reused.  
   - *Unresolved Cases:* If a tool’s output is not required for the deliverable, its use may be optional but must not interfere with required steps.  

**Observations Establish:**  
- The trajectory R19 failed because `dictionary_attached` was missing at publication (step 4).  
- The initial missing outputs included `dictionary_attached`, which was never created.  
- The `inspect` tool confirmed available outputs before steps (e.g., step 3), but critical steps like `load_dictionary` were omitted.  

**Distinguished Cases:**  
- **Ruled Out:** Publishing without `dictionary_attached` (as in R19) results in rejection.  
- **Untested Possibility:** Could alternative steps (e.g., `map_lines` or `aggregate`) have been performed first? The evidence does not confirm or deny this, as the trajectory terminated early.  

**Preserved Alternatives:**  
- The order of non-critical operations (e.g., `expand_account` vs. `expand_period`) may vary without affecting the outcome.  
- The necessity of `load_dictionary` depends on the deliverable’s requirements, which are not fully specified in the example.  

**Citation:** Trajectory R19 (step 4) explicitly rejects publication due to missing `dictionary_attached`, establishing the dependency.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Direct Publication of `source_rows` After Expansion

**Supported Rules:**  
1. **Expansion Prerequisites:** `source_rows` becomes available after expanding `period_expanded` and `store_expanded` (steps 2 and 3 in trajectory R20).  
2. **Direct Publication:** Once `source_rows` is available, it can be published directly without requiring `map_lines` or `aggregate` (steps 4 and 5).  
3. **Voiding Risk:** Applying redundant operations (e.g., `map_lines`, `aggregate`) after `source_rows` is available may void the candidate, as seen in trajectory R20's failed publication.  

**Applicability:**  
- Valid when the deliverable explicitly requires `source_rows` (e.g., "Deliver one original posting per row...").  
- Applicable only if `source_rows` is already present in `available_outputs` after expansion steps.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `source_rows` require additional processing (e.g., mapping) in other configurations?  
- **Ruled Out:** The trajectory's failed publication confirms that `map_lines` and `aggregate` are unnecessary for this deliverable.  

**Citations:**  
- Trajectory R20: `source_rows` appears in `available_outputs` after step 3 (expand_store), but publication fails after redundant steps (steps 4–6).  
- Observations: `source_rows` was present before `map_lines` and `aggregate`, indicating direct publication is feasible.  

**Note:** This skill does not establish a universal rule; it applies only to cases where `source_rows` is explicitly required and available post-expansion.
</trajectory_skill>