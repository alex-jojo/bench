<trajectory_skill id="R01">


### Provisional Skill: Period Expansion and Publication  
**Supported Rule:** If the required output is `period_expanded`, expand the period group directly and publish the worksheet.  
**Applicability:** Valid when the target deliverable explicitly requires materializing the period key (e.g., "period_expanded" is the sole required output).  
**Observations:**  
- Trajectory **R01** confirms that expanding `period_expanded` (Step 2) and publishing (Step 4) achieved the task success with `period_expanded` as the only required output.  
- The inspection steps (Steps 1 and 3) were redundant in this case but did not invalidate the process.  
- The terminal outcome (`task_success`: `true`, `correct_submission`: `true`) rules out errors in the core sequence of expanding the period and publishing.  

**Unresolved Cases:**  
- **Untested Possibility:** If additional outputs (e.g., `store_expanded`, `mapped_rows`) were required, this sequence would fail. However, the evidence here rules out such scenarios since the deliverable explicitly targeted `period_expanded`.  
- **Alternative Explanation:** The `inspect` steps might have been included to verify prerequisites, but they were not strictly necessary for the successful outcome.  

**Caveat:** This rule applies only to cases where `period_expanded` is the sole required output. Other workflows may necessitate additional steps (e.g., loading dictionaries or mapping lines).
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Store Expansion for Target Output

**Rule:**  
When the required deliverable is `store_expanded`, apply the `expand_store` tool directly. This action materializes the store key on records, fulfilling the target.  

**Applicability:**  
This rule applies in scenarios where the worksheet already contains the supplier's batch (`base_worksheet`) and the `account_index` is available. It assumes the `store_expanded` output is explicitly required, and no further grouping (e.g., `period_expanded`) is needed for the deliverable.  

**Observations from Trajectory R02:**  
- The `expand_store` tool produced `store_expanded` (step 3), which was the required output.  
- The `publish` step succeeded after `store_expanded` was available, confirming its sufficiency.  
- The `expand_period` step (step 2) was performed but not strictly necessary for the final deliverable, suggesting it may be an optional preparatory step in some contexts.  

**Unresolved Cases:**  
- **Untested Possibility:** Expanding `period_expanded` or `account_expanded` might be required in other workflows involving additional grouping or mapping (e.g., if `mapped_rows` or `store_totals` were needed).  
- **Evidence Rules Out:** The trajectory confirms that `store_expanded` alone satisfies the "store handoff" task, making further expansions unnecessary in this specific case.  

**Alternative Explanations:**  
- The `expand_period` step could be a redundant action in this instance, but it might be required in workflows involving time-based aggregation (e.g., if `store_totals` were part of the deliverable).  
- The absence of `map_lines` or `load_dictionary` suggests that this trajectory bypassed mapping and dictionary steps, which could be valid if the deliverable does not require reporting lines or account translation.  

**Caveat:**  
A single trajectory cannot establish an "always" or "never" rule. This skill is provisional and should be validated against cases requiring additional grouping or mapping.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Account Expansion for Required Output**

**Supported Rule**:  
If the required output is `account_expanded`, expanding the account group directly produces it, and publication can proceed once this output is available. This is confirmed by the trajectory where expanding `account` (step 3) generated the required output, enabling successful publication (step 4).  

**Applicability**:  
This rule applies when the target deliverable explicitly requires `account_expanded` and no other grouping expansions (e.g., `period` or `store`) are needed. The trajectory demonstrates that expanding `account` alone suffices in this case.  

**Unresolved Cases**:  
- **Untested Possibility**: Whether expanding other groups (e.g., `period` or `store`) is mandatory in scenarios where `account_expanded` depends on nested groupings.  
- **Ruled Out**: The evidence shows that expanding `period` and `store` first (steps 1–2) was unnecessary for achieving `account_expanded` in this instance.  

**Observations**:  
- **Step 3** confirmed `account_expanded` was generated after expanding the account group.  
- **Step 4** validated publication success, indicating the required output was met.  
- **Terminal Feedback**: The task succeeded with 4 calls, confirming the efficiency of this approach.  

**Alternative Explanations**:  
- Other group expansions might be required in different contexts (e.g., if `account_expanded` depends on `period_expanded` or `store_expanded`).  
- The order of expansions (e.g., `period` → `store` → `account`) may vary depending on worksheet structure, but this trajectory shows `account` expansion alone suffices for the stated deliverable.  

**Citation**: Trajectory `R03` (synthetic) demonstrates this rule in action.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: Dictionary Attachment as a Direct Submission Path  
**Supported Rule**: When the required output is `dictionary_attached` and the worksheet already contains `base_worksheet` and `account_index`, loading the dictionary (`load_dictionary`) is sufficient to satisfy the deliverable, followed by publication.  
**Applicability**: Valid when the task explicitly requires `dictionary_attached` and no other grouping expansions (e.g., `expand_account`, `expand_period`, `expand_store`) or mappings (`map_lines`) are needed.  
**Unresolved Cases**:  
- If additional outputs (e.g., `store_totals`, `mapped_rows`) were required, this path would fail.  
- If the dictionary was already attached in the starting stock, this step would be redundant.  
**Evidence**: Trajectory R04 confirms that `load_dictionary` directly produces the required `dictionary_attached`, enabling publication without further processing. Alternative steps like `expand_*` or `map_lines` are unnecessary here.  
**Caveat**: This does not preclude scenarios where auxiliary steps are required for other deliverables.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rule**: When the target is to deliver original postings with reporting lines assigned to source accounts, the sequence `load_dictionary → expand_account → map_lines → publish` is valid if the starting_stock includes `base_worksheet`, `period_expanded`, `store_expanded`, and `account_index`. This sequence ensures the required output `mapped_rows` is generated before publication.  

**Applicability**:  
- **Confirmed**: The trajectory (R05) demonstrates that loading the dictionary (`load_dictionary`) and expanding the account (`expand_account`) are prerequisites for `map_lines`, which produces `mapped_rows`. Publishing follows directly once the required output is available.  
- **Unresolved**: The absence of `source_rows` in the initial state (but its presence in step 2) suggests ambiguity about whether `source_rows` is a required input or a byproduct of earlier steps. This could imply alternative workflows if `source_rows` is missing in other contexts.  

**Excluded Possibilities**:  
- The evidence rules out executing `map_lines` before `expand_account` or `load_dictionary`, as the trajectory’s success depends on these steps being completed first.  
- Publishing cannot occur without `mapped_rows`, as seen in the terminal outcome where publication was accepted only after `mapped_rows` was available.  

**Caveat**: This rule is derived from a single successful trajectory and does not account for variations in starting_stock or tool availability in other instances.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Mapping Requires Indexing and Dictionary Attachment

**Supported Rules:**  
1. **Prerequisite Dependency:** `map_lines` (producing `mapped_rows`) requires prior completion of `index_accounts` (generating `account_index`) and `load_dictionary` (attaching `dictionary_attached`).  
2. **Sequential Execution:** `map_lines` must follow `index_accounts` and `load_dictionary` to ensure valid mapping of source accounts to reporting lines.  
3. **Publication Timing:** `publish` can be executed immediately after `map_lines` if `mapped_rows` is the sole required output, as demonstrated in trajectory R06.  

**Applicability:**  
This sequence applies to work orders requiring `mapped_rows` as the deliverable, where `source_rows` and account-related expansions (`account_expanded`, `period_expanded`, `store_expanded`) are already available.  

**Unresolved Cases:**  
- **Alternative Paths:** If additional outputs (e.g., `store_totals`) are required, `aggregate` may need to be interleaved, but this was not tested in R06.  
- **Tool Order Flexibility:** The trajectory assumes `index_accounts` and `load_dictionary` precede `map_lines`, but other valid orderings (e.g., `load_dictionary` first) might exist.  

**Evidence Rules Out:**  
- Skipping `index_accounts` or `load_dictionary` before `map_lines` would fail, as these tools provide critical prerequisites for mapping.  
- Publishing before `map_lines` completes would void the candidate, as observed in the terminal feedback (`candidate_voided`: false only after correct steps).  

**Citation:**  
Trajectory R06 (synthetic) demonstrates successful execution via `index_accounts → load_dictionary → map_lines → publish`, validating the dependency chain.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Store Totals Publication Sequence**

**Supported Rules:**  
1. **Dependency Chain for `store_totals`:**  
   - `load_dictionary` must precede `map_lines`, which must precede `aggregate`, which must precede `publish`.  
   - This sequence ensures the dictionary is attached, lines are mapped, and aggregation can occur before final submission.  

2. **Prerequisite Validation:**  
   - If `dictionary_attached` is missing, `map_lines` and `aggregate` cannot proceed.  
   - If `mapped_rows` is absent, `aggregate` fails to produce `store_totals`.  

**Applicability:**  
This sequence applies when the required output is `store_totals`, and the starting stock includes `account_index`, `source_rows`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  

**Unresolved Cases:**  
- **Alternative Orderings:** Could `expand_*` tools (e.g., `expand_store`) be interleaved without disrupting the chain? The trajectory does not test this.  
- **Missing Prerequisites:** If `account_index` is absent, `map_lines` might fail, but this scenario is not observed here.  

**Citations:**  
- **Trajectory R07** confirms the sequence `load_dictionary → map_lines → aggregate → publish` achieves `store_totals` with 4 calls.  
- Observations rule out skipping `load_dictionary` or `map_lines` (e.g., `aggregate` fails without `mapped_rows`).  

**Note:** This example does not establish universal rules; other workflows may vary based on starting stock or tool availability.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: **Expanding Account, Period, and Store Groups Enables Source Rows Publication**

**Supported Rules:**  
- **Necessity of Expansions:** If the required deliverable is `source_rows`, and the worksheet contains `account_index` and `dictionary_attached` (from starting_stock), then expanding the `account`, `period`, and `store` groups is required to generate `source_rows`.  
- **Publication Timing:** Once these expansions are completed, `source_rows` becomes available for publication.  

**Observations from Trajectory R08:**  
- Expanding `period` (Step 1) and `store` (Step 2) first, followed by `account` (Step 3), resulted in `source_rows` appearing in `available_outputs` (Step 3 observation).  
- Publishing immediately after `account_expanded` was accepted (`task_success`: true, `publication_accepted`: true).  
- The sequence of expansions (period → store → account) aligns with the observed availability of `source_rows`.  

**Untested Possibilities:**  
- Could fewer expansions (e.g., only `account`) suffice? The trajectory does not test this, but the evidence shows that all three expansions were performed.  
- Could `map_lines` or `aggregate` be omitted in other cases? This trajectory skips these tools, but the deliverable (`source_rows`) was achieved without them, suggesting alternative workflows.  

**Unresolved Cases:**  
- The role of `account_index` and `dictionary_attached` in generating `source_rows` is inferred but not explicitly validated.  
- The dependency chain between expansions and `source_rows` remains unproven for other configurations (e.g., missing `dictionary_attached`).  

**Applicability:**  
This skill applies to work orders requiring `source_rows` with starting_stock including `account_index` and `dictionary_attached`. It does **not** establish an "always" rule but provides a valid path based on this instance.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Account Index Delivery via Expansion and Mapping

**Supported Rules:**  
1. **Expansion Prerequisite:** The `expand_account` tool must be applied before `index_accounts` to generate the `account_expanded` output, which is a prerequisite for building the `account_index`.  
   - *Observation (Trajectory R09):* `expand_account` (Step 2) produces `account_expanded`, enabling `index_accounts` (Step 3) to generate `account_index`.  
   - *Evidence:* The `account_index` was successfully created after `expand_account`, and the publication (Step 4) accepted the deliverable.  

2. **Direct Publication:** Once `account_index` is produced, `publish` can be used to submit the worksheet, as the required output is met.  
   - *Observation (Trajectory R09):* `publish` (Step 4) was accepted after `account_index` was generated, confirming the deliverable met the target.  

**Unresolved Cases:**  
- **Alternative Paths:** The trajectory does not test whether `load_dictionary` or `map_lines` are required for the account index. While these tools are available, their necessity depends on external data dependencies not observed here.  
- **Order Flexibility:** The sequence `expand_account → index_accounts → publish` is validated, but other valid sequences (e.g., `expand_account → load_dictionary → index_accounts`) might exist in different contexts.  

**Caveats:**  
- This example does not establish an "always" rule; other workflows may require additional steps.  
- The success of `publish` hinges on the presence of `account_index`, not other outputs like `mapped_rows` or `store_totals`.  

**Applicability:**  
Use this skill when the target deliverable is `account_index`, and the starting_stock includes `base_worksheet`, `period_expanded`, and `store_expanded`. Avoid applying `index_accounts` without first expanding the account group.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**Sequence of Operations for Generating `mapped_rows`**  
- **Required Steps**:  
  1. Expand the store group (`expand_store`) to unlock store-level data.  
  2. Load the account dictionary (`load_dictionary`) to map source accounts to reporting lines.  
  3. Expand the account group (`expand_account`) to access detailed account data.  
  4. Map lines to source rows (`map_lines`) using the dictionary and expanded groups.  
  5. Publish the worksheet once `mapped_rows` is generated.  

**Observations Established**:  
- The trajectory confirms that these steps are **sufficient** for producing `mapped_rows` in this instance, as the publication was accepted with no errors.  
- The order of operations (store → dictionary → account → mapping) aligns with dependencies: expanding groups unlocks data required for mapping, and the dictionary is critical for linking source accounts to reporting lines.  

**Untested Possibility vs. Ruled-Out Cases**:  
- **Untested**: Alternative step orders (e.g., expanding account before store) might work in other scenarios but are not validated here.  
- **Ruled Out**: Skipping `load_dictionary` or `expand_account` would fail, as these steps are prerequisites for `map_lines` (confirmed by the terminal success of the trajectory).  

**Limitations**:  
- This sequence is **specific to the given work order** and does not generalize to all cases (e.g., different deliverables like `store_totals` require `aggregate`).  
- A single success does not prove this is the **only valid path**, but it is a **valid and optimal path** under the recorded conditions.  

**Alternative Explanations**:  
- If `source_rows` were missing, the trajectory might have failed, but the initial `starting_stock` included it, ensuring `map_lines` could proceed.  
- The `period_expanded` group was already present, so no need to expand it further.  

**Applicability**:  
This skill applies to work orders requiring `mapped_rows` with pre-existing `base_worksheet`, `period_expanded`, and `account_index` as starting points.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Order of Expansion Operations**

**Supported Rules:**  
- **Expand_store must be performed after mapping lines (map_lines) and index_accounts to ensure data readiness.**  
- **Attempting to expand_store prematurely (before mapping) invalidates the candidate, as evidenced by trajectory R11's failure.**  

**Applicability:**  
This rule applies when the target deliverable requires `store_expanded`, and the worksheet contains `base_worksheet` with unprocessed source data. It ensures prerequisites like `mapped_rows` and `account_index` are completed before expansion.  

**Unresolved Cases:**  
- **Dependency on other expansions (e.g., `expand_account` or `expand_period`)**: The trajectory does not test whether these must precede `expand_store`.  
- **Alternative prerequisites**: Untested if `dictionary_attached` or `aggregate` operations influence expansion validity.  

**Observations:**  
- Trajectory R11 failed at Step 4 when `expand_store` was attempted before `map_lines`, resulting in a voided candidate.  
- `index_accounts` and `load_dictionary` were completed, but insufficient for expansion alone.  

**Caveats:**  
A single failure does not confirm a universal rule. Further testing is required to determine if `expand_store` depends on other operations or if it can be interleaved with mapping.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Timing and Dependencies

**Supported Rules:**  
1. **Load Dictionary Prerequisite:** The `load_dictionary` tool must be applied before operations that depend on the dictionary (e.g., `map_lines`, `index_accounts`).  
   - *Applicability:* Valid in cases where the dictionary is required for subsequent processing steps.  
   - *Unresolved:* The trajectory shows `load_dictionary` failed after expanding `store` and `account`, suggesting dependencies on prior expansions or missing prerequisites (e.g., dictionary availability).  

2. **Void Risk After Expansion:** Expanding groups (`expand_store`, `expand_account`) may invalidate the candidate worksheet, rendering subsequent operations (e.g., `load_dictionary`) ineffective.  
   - *Applicability:* Relevant when expansions are performed before critical steps like dictionary attachment.  
   - *Unresolved:* The failure in this case could stem from irreversible processing conflicts (e.g., duplicate operations) rather than expansion order.  

**Ruled Out:**  
- **Always-Failure Rule:** `load_dictionary` does not universally fail after expansions; this trajectory’s failure may reflect specific state constraints (e.g., missing dictionary input).  

**Untested Possibilities:**  
- The dictionary might require explicit input attachment before expansion steps.  
- Alternative tool orders (e.g., `load_dictionary` before expansions) could succeed.  

**Observations:**  
- Trajectory R12’s failure (step 4) confirms that `load_dictionary` can void the candidate if applied after `expand_store` and `expand_account`.  
- The initial `starting_stock` lacked the dictionary, implying it must be explicitly attached via `load_dictionary`.  

**Preserved Alternatives:**  
- The failure might result from a missing prerequisite (e.g., unattached dictionary) rather than expansion order.  
- Other workflows might succeed by reordering expansions or ensuring dictionary availability prior to processing.  

**Note:** A single example cannot establish universal rules. This skill applies to the observed conditions but does not preclude alternative explanations in other contexts.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: **Account Expansion Requires Dictionary Attachment**

**Supported Rules:**  
1. **Dictionary Attachment as Prerequisite:** The `expand_account` tool cannot be applied without first attaching the account dictionary (`load_dictionary`). This is inferred from the trajectory where `expand_account` failed irreversibly after being called before `load_dictionary`.  
2. **Order of Operations:** Expanding account groups (`expand_account`) must occur after loading the dictionary (`load_dictionary`) and indexing accounts (`index_accounts`), as these steps establish the necessary linkage between source accounts and supplier records.  

**Observations Establish:**  
- The trajectory `R13` failed at step 4 when `expand_account` was called, resulting in a `candidate_void` due to missing prerequisites.  
- The initial `starting_stock` included `account_index` but not `dictionary_attached`, indicating the dictionary was not loaded before attempting expansion.  
- The `inspect` step after `expand_period` confirmed `period_expanded` was available, but `account_expanded` was not, highlighting the dependency chain.  

**Untested Possibilities:**  
- **Alternative Prerequisite:** Could `index_accounts` or `map_lines` be required before `expand_account`? The evidence does not rule this out, as the failure could stem from multiple missing steps.  
- **Tool-Specific Constraints:** The `expand_account` tool might require additional outputs (e.g., `source_rows`) not explicitly listed in the trajectory.  

**Ruled Out:**  
- **Direct Expansion Without Dictionary:** The irreversible failure of `expand_account` confirms that the dictionary must be attached prior to expansion.  
- **Independent Expansion:** The failure rules out the possibility of expanding account groups without first establishing the account index or dictionary linkage.  

**Reservations:**  
- The trajectory does not explicitly test the sequence `load_dictionary → index_accounts → expand_account`, leaving ambiguity about whether `index_accounts` is strictly required.  
- The failure could also stem from resource constraints (e.g., work units) or unobserved dependencies, though the tool’s description emphasizes prerequisite checks.  

**Applicability:**  
This skill applies to workflows requiring `account_expanded` as a deliverable, where the dictionary and index must be attached/processed before expansion. It does not apply to cases where `expand_account` is used in isolation or where other tools (e.g., `aggregate`) are the primary focus.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Avoid Redundant `index_accounts` When `account_index` Exists  

**Supported Rules:**  
- If `account_index` is already present in `available_outputs`, applying `index_accounts` will irreversibly void the candidate (as observed in trajectory R14).  
- Expanding period groups (`expand_period`) before `index_accounts` may not resolve prerequisites if `account_index` is already supplied.  

**Applicability:**  
This rule applies when the base worksheet includes `account_index` (as in this instance) and when `index_accounts` is attempted after inspecting `available_outputs`.  

**Unresolved Cases:**  
- The failure in R14 could stem from either redundant processing (supplier already performed `index_accounts`) or missing prerequisites (e.g., unexpanded account groups). Further testing is needed to distinguish between these scenarios.  

**Citations:**  
- Trajectory R14: `index_accounts` caused a `candidate_void` when `account_index` was already available.  
- Observations: `available_outputs` included `account_index` before `index_accounts` was applied, suggesting redundancy.  

**Alternative Explanations:**  
- The failure might be due to unexpanded account groups (e.g., missing `expand_account`) rather than redundancy.  
- The order of operations (e.g., `expand_period` before `index_accounts`) may interact with prerequisites in ways not yet tested.  

**Actionable Guidance:**  
Check `available_outputs` before applying `index_accounts`. If `account_index` exists, skip this step to avoid voiding the candidate.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: `map_lines_requires_source_rows`

**Supported Rule:**  
The `map_lines` tool requires the presence of `source_rows` as a prerequisite. If `source_rows` are not available, invoking `map_lines` will result in an irreversible failure (candidate void), as observed in trajectory **R15**.

**Applicability:**  
This rule applies when the target deliverable includes mapped reporting lines (e.g., `mapped_rows`), and the workflow includes the `map_lines` tool. It is critical to verify the availability of `source_rows` before invoking `map_lines`.

**Unresolved Cases:**  
- **Alternative Prerequisites:** While `source_rows` are explicitly missing in R15, other untested dependencies (e.g., `dictionary_attached` or `account_index`) might also influence `map_lines` success. However, the evidence from R15 rules out these as the direct cause of the failure.  
- **Base Worksheet Role:** The `base_worksheet` is listed in `starting_stock`, but its contents (e.g., whether it contains `source_rows`) are unspecified. This ambiguity leaves open the possibility that `source_rows` could be derived from the base worksheet, though this was not tested in R15.

**Observations:**  
- **R15 Step 4:** The `map_lines` action failed with a candidate void, confirming that missing `source_rows` (not present in `available_outputs`) caused the failure.  
- **R15 Initial State:** `source_rows` were listed as initially missing, aligning with the failure.  

**Caveats:**  
- A single failure (R15) does not establish a universal "always" rule. For example, `map_lines` might succeed in other contexts if `source_rows` are derived from the `base_worksheet` or another source.  
- The absence of `source_rows` in R15 does not preclude other workflows from using `map_lines` successfully if `source_rows` are explicitly provided.  

**Actionable Guidance:**  
Before invoking `map_lines`, explicitly check for `source_rows` in `available_outputs`. If absent, ensure they are generated or sourced from the `base_worksheet` or other preprocessed outputs.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Dictionary Attachment as a Prerequisite for Mapping**

**Supported Rules:**  
- **Load Dictionary Before Mapping:** The `load_dictionary` tool must be executed prior to `map_lines` to ensure the account dictionary is attached, as its absence causes the mapping operation to void the candidate.  
- **Dependency Chain:** `map_lines` requires `dictionary_attached` as a prerequisite, which is not automatically available in the initial worksheet.  

**Applicability:**  
This rule applies when the target deliverable involves mapping lines (e.g., `mapped_rows`) and the worksheet lacks the `dictionary_attached` output. It is critical in workflows where the account dictionary is not preloaded.  

**Unresolved Cases:**  
- **Alternative Prerequisites:** The trajectory does not confirm whether `map_lines` could succeed without `dictionary_attached` in other contexts (e.g., if the dictionary is implicitly available).  
- **Tool Order Flexibility:** While `load_dictionary` is necessary here, the tool order (e.g., `expand_account` before `load_dictionary`) may vary depending on other constraints.  

**Cited Evidence:**  
- **Trajectory R16** (step 4): Attempting `map_lines` without `dictionary_attached` resulted in a candidate void, confirming the necessity of `load_dictionary`.  
- **Initial Missing Outputs:** `dictionary_attached` was listed as missing, indicating it was not supplied or generated earlier.  

**Note:** This rule is provisional and applies to the observed conditions in this instance. It does not generalize to all scenarios where `map_lines` is used.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Use `map_lines` for Reporting-Line Assignment**

**Supported Rules:**  
- If the target deliverable requires assigning reporting lines to source accounts (`mapped_rows`), use the `map_lines` tool.  
- Avoid using `aggregate` unless explicitly required to produce `store_totals`, as it may void the candidate workflow.  

**Applicability:**  
This rule applies when the starting_stock includes `source_rows` and `account_index`, and the required_output is `mapped_rows`. The trajectory demonstrates that attempting to use `aggregate` prematurely (before `map_lines`) caused a failure, indicating a dependency on the correct tool sequence.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_account` or `load_dictionary` be prerequisites for `map_lines` in other contexts?  
- **Evidence Rules Out:** Using `aggregate` when `mapped_rows` is the target deliverable, as it triggered a candidate void in this instance.  

**Citation:**  
Trajectory `R17` (step 4) shows that applying `aggregate` failed, while `map_lines` was not executed. This rules out `aggregate` for this task but does not preclude its use in workflows requiring `store_totals`.  

**Alternative Explanations:**  
- The failure might stem from missing prerequisites (e.g., unexpanded groups), but the trajectory does not confirm this.  
- `map_lines` could depend on additional steps (e.g., `load_dictionary` or `index_accounts`), which were already completed in this case.  

**Conclusion:**  
The workflow must prioritize `map_lines` over `aggregate` when `mapped_rows` is the goal. This skill avoids the error observed in `R17` but does not generalize to all scenarios.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill:  
**Rule**: When the required output is `account_expanded`, the operation `expand_account` must be executed before `publish`.  
**Applicability**: This rule applies to work orders requiring `account_expanded` as a deliverable, where the initial state lacks this output.  
**Unresolved Cases**: If `account_expanded` is not required, other expansions (e.g., `period_expanded`, `store_expanded`) may suffice, but this trajectory does not test such scenarios.  

### Observations:  
- **Trajectory R18** failed to produce `account_expanded`, leading to a rejected publication.  
- The steps `expand_period` and `expand_store` were performed, but `expand_account` was omitted, leaving the required output unmet.  
- The terminal feedback confirms that `account_expanded` was not completed, necessitating its inclusion for a valid submission.  

### Distinction:  
- **Tested**: Expanding non-account groups (period/store) does not fulfill the requirement for `account_expanded`.  
- **Untested**: Whether additional steps (e.g., `map_lines`, `aggregate`) or alternative sequences could bypass the missing `account_expanded` output.  

This skill is specific to the `account_expanded` deliverable and does not generalize to other outputs.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Dictionary Attachment Precedence**

**Supported Rule:**  
The `load_dictionary` tool must be executed **before** `publish` to ensure the required output `dictionary_attached` is available. Failing to do so results in a rejected publication.  

**Applicability:**  
This rule applies when the target deliverable explicitly requires `dictionary_attached` (e.g., "dictionary handoff" work orders). It is critical in workflows where the dictionary is a mandatory prerequisite for publication.  

**Unresolved Cases:**  
- If `dictionary_attached` is not a required output, this rule does not apply.  
- Other outputs (e.g., `mapped_rows`, `store_totals`) may also be prerequisites, but this trajectory only confirms the necessity of `dictionary_attached`.  

**Evidence:**  
- **Trajectory R19** failed to call `load_dictionary`, leading to a `publication_rejected` outcome.  
- The `available_outputs` after step 2 lacked `dictionary_attached`, confirming its absence as the root cause.  

**Alternative Explanations:**  
- The sequence might require additional steps (e.g., `map_lines`, `index_accounts`) before `load_dictionary`, but this trajectory does not test such dependencies.  
- The `inspect` tool could verify missing prerequisites, but it was not used before `publish` in this case.  

**Caveat:**  
A single failure does not confirm an "always" rule. Further testing is needed to validate if `load_dictionary` is universally required or context-dependent.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**"Load the dictionary, expand store and account groups, then publish to deliver source_rows."**  

#### Observations Established:  
1. **Loading the dictionary** (`load_dictionary`) is necessary to attach the account dictionary, as it is a prerequisite for subsequent operations like `map_lines` and `index_accounts`.  
2. **Expanding store** (`expand_store`) and **account** (`expand_account`) groups are critical to unlock the `source_rows` output, which is the required deliverable. These steps ensure access to the original postings and their associated metadata (period, store, source account).  
3. **Publication rejection** occurred after step 6 (`publish`), suggesting that the final worksheet did not fully meet the deliverable criteria. This implies that **`source_rows` alone may not suffice** or that additional steps (e.g., `map_lines`, `aggregate`) were mistakenly included.  

#### Distinguished Possibilities:  
- **Untested possibility**: The `map_lines` and `aggregate` steps might be unnecessary for the target deliverable (`source_rows`), as `source_rows` was already available after step 3.  
- **Evidence rules out**: The inclusion of `map_lines` and `aggregate` could have introduced dependencies or altered the worksheet state, leading to the publication rejection. The trajectory’s steps included these operations, but they were not required for the initial required output.  

#### Alternative Explanations:  
- The `source_rows` might require further validation (e.g., formatting, filtering) before publication, even though it was available.  
- The publication rejection could stem from a misalignment between the deliverable’s requirements and the worksheet’s state, such as missing metadata or incorrect grouping keys.  

#### Applicability:  
This skill applies when the target deliverable is **`source_rows`** and the required outputs include `base_worksheet`, `period_expanded`, and `account_index`. It assumes that `source_rows` is directly accessible after expanding store and account groups, without needing intermediate mapping or aggregation.  

#### Unresolved Cases:  
- Whether `map_lines` is required for `source_rows` depends on the exact formatting or validation rules of the deliverable, which are not explicitly defined in the context.  
- The publication rejection could be due to unobserved constraints (e.g., missing work units, incorrect grouping keys), which are not addressed in the trajectory.  

**Citation**: Trajectory `R20` shows `source_rows` becomes available after `expand_account` (step 3), but the publication failed after including unnecessary steps.
</trajectory_skill>