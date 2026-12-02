<trajectory_skill id="R01">


### Provisional Skill: **Direct Expansion for Store Key Materialization**

**Supported Rule:**  
If the required deliverable is `store_expanded`, expanding the store group (`expand_store`) directly satisfies the output requirement, allowing immediate publication. This avoids unnecessary steps like mapping, indexing, or aggregation.  

**Applicability:**  
This rule applies specifically to work orders requiring `store_expanded` as the sole deliverable, where the base worksheet already contains the supplier's batch and no intermediate processing (e.g., account or period expansion) is needed.  

**Unresolved Cases:**  
- **Alternative Paths:** If additional outputs (e.g., `mapped_rows`, `store_totals`) were required, this trajectory’s steps would be insufficient.  
- **Resource Constraints:** If work units were limited, premature publication might fail. However, in this case, 6 work units remained post-expansion.  

**Evidence:**  
- **Trajectory R01** confirms that `expand_store` produces `store_expanded` (step 2), enabling publication (step 4) without further processing.  
- **Observation:** The terminal outcome (`task_success`: true) validates that `store_expanded` alone meets the deliverable requirement.  

**Excluded Possibility:**  
The evidence rules out the need for intermediate steps like `map_lines` or `aggregate` in this case, as the required output was achieved directly via `expand_store`.  

**Caveat:**  
This rule is instance-specific. Other work orders may require additional steps (e.g., dictionary attachment or account expansion) depending on their deliverables and initial worksheet state.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: **Account Expansion for Source Code Materialization**

**Supported Rule**:  
If the required deliverable explicitly demands `account_expanded` and it is not already present in `available_outputs`, then **expand the account group** using `expand_account` before publication. This action directly generates the necessary output to materialize source account codes on records.

**Applicability**:  
Valid for work orders requiring `account_expanded` as a deliverable, where initial `available_outputs` lack this key. Confirmed by trajectory **R02**, where `expand_account` produced `account_expanded` (step 3), enabling successful publication (step 4).  

**Unresolved Cases**:  
- **Alternative Path**: Could `map_lines` or `index_accounts` indirectly achieve the same result? The evidence rules this out here, as `account_expanded` was explicitly required and not derivable from other outputs in this instance.  
- **Redundancy**: If `account_expanded` were already present (e.g., via supplier pre-processing), this step would be unnecessary. However, this scenario is not tested in the provided trajectory.  

**Observation**:  
Trajectory **R02** demonstrates that `expand_account` is a critical step for fulfilling the "hand off worksheet with original source account codes" requirement. The successful publication after this step confirms its necessity in this context.  

**Caveat**:  
This rule is provisional and applies only to cases mirroring **R02**'s conditions. Other workflows may require additional steps or differ in dependency chains.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Direct Expansion for Required Output

**Supported Rule:**  
If the required output is an expanded group (e.g., `period_expanded`), directly expanding that group is sufficient to satisfy the deliverable. This is validated by trajectory **R03**, where expanding `period_expanded` was the final step before successful publication. The required output was achieved without needing additional expansions (e.g., `store_expanded`, `account_expanded`), which were performed earlier but not strictly necessary for the target.

**Observations:**  
- Trajectory **R03** achieved the target (`period_expanded`) by expanding the period group directly.  
- The publication was accepted (`publication_accepted`) after this step, confirming the deliverable met the requirements.  
- The sequence included redundant expansions (`store_expanded`, `account_expanded`), but the terminal outcome shows these were not critical for the specific target.  

**Unresolved Cases:**  
- **Alternative Explanation:** Expanding other groups (e.g., `store_expanded`, `account_expanded`) might be prerequisites for period expansion in other contexts, but **R03** demonstrates that this is not always required.  
- **Untested Possibility:** If the target required aggregation (`store_totals`) or mapping (`mapped_rows`), additional steps would be necessary. However, this case only involves a single expansion.  

**Applicability:**  
This rule applies when the deliverable explicitly requires an expanded group (e.g., `period_expanded`, `store_expanded`). It does **not** apply to cases requiring aggregation, mapping, or multiple expansions.  

**Caveat:**  
A single successful instance (e.g., **R03**) cannot establish a universal "always" rule. Other workflows may require additional steps depending on the worksheet's initial state or dependencies.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Account Index Generation and Publication

**Supported Rules:**  
1. **Direct Indexing:** If the required output is `account_index` and the starting stock includes `dictionary_attached`, use the `index_accounts` tool directly after an initial `inspect` to confirm prerequisites. This produces the required output without needing intermediate expansions (e.g., `expand_account`).  
2. **Post-Processing Inspection:** After generating `account_index`, perform a second `inspect` to verify its availability before publishing. This ensures the worksheet meets the deliverable criteria.  
3. **Immediate Publication:** Once `account_index` is confirmed, publish the worksheet. This avoids unnecessary steps and adheres to the "fewest calls" constraint.  

**Applicability:**  
- Valid when the target is to deliver `account_index` and the starting stock includes `dictionary_attached`.  
- Requires no additional expansions (e.g., `expand_account`, `expand_period`) if the `dictionary_attached` is already present.  

**Unresolved Cases:**  
- **Alternative Paths:** If `dictionary_attached` is missing, `load_dictionary` would be necessary, but this trajectory does not test that scenario.  
- **Complex Dependencies:** If the deliverable required aggregating or mapping data (e.g., `store_totals`, `mapped_rows`), additional steps like `aggregate` or `map_lines` might be needed, but this case does not explore such dependencies.  

**Citations:**  
- Trajectory **R04** demonstrates that `index_accounts` directly produces `account_index` when `dictionary_attached` is present.  
- The terminal outcome (`task_success`: `true`) confirms that publishing after `account_index` is valid.  
- The absence of `expand_*` tools in the critical path rules out their necessity for this specific deliverable.  

**Note:** This skill assumes the starting stock includes `dictionary_attached`. If absent, the workflow would diverge, but this case does not address that scenario.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Mapping Requires Indexing and Period Expansion

**Supported Rules:**  
To produce the required output `mapped_rows` for reporting-line detail, the following steps must be executed in sequence:  
1. **Index Accounts** (`index_accounts`) to create `account_index`, linking source accounts to supplier records.  
2. **Expand Period** (`expand_period`) to generate `period_expanded`, ensuring period-level grouping is available.  
3. **Map Lines** (`map_lines`) using the indexed accounts and expanded period to assign reporting lines to source postings.  
4. **Publish** (`publish`) once `mapped_rows` is achieved.  

**Applicability:**  
This sequence is valid when the target deliverable is `mapped_rows`, and the starting_stock includes `account_expanded` and `store_expanded` but lacks `account_index` or `period_expanded`. The evidence confirms that skipping `index_accounts` or `expand_period` would void the candidate (as per the irreversible failure rule), making these steps necessary in this context.  

**Unresolved Cases:**  
- **Alternative Prerequisites:** If `account_index` or `period_expanded` were already present in starting_stock, this sequence might be shortened. However, this instance explicitly requires their creation.  
- **Order Flexibility:** While the trajectory orders `expand_period` before `map_lines`, other valid sequences (e.g., expanding store first) might exist if the target required different grouping keys.  

**Cited Evidence:**  
- Trajectory `R05` demonstrates that `index_accounts` and `expand_period` are prerequisites for `map_lines`, as their outputs (`account_index`, `period_expanded`) are listed as newly completed required outputs.  
- The terminal outcome confirms that skipping these steps would result in an irreversible failure, as the required outputs would remain unmet.  

**Note:** This skill applies to this instance but does not establish a universal rule. Other workflows may vary based on starting_stock and target requirements.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **"Mapping Workflow for Reporting Lines"**

**Supported Rules:**  
1. **Dictionary Attachment First:** `load_dictionary` must precede `index_accounts` to establish the account index linkage.  
   - *Applicability:* Required when the account dictionary is not pre-attached to the worksheet.  
   - *Evidence:* Trajectory R06 successfully uses `load_dictionary` (Step 1) before `index_accounts` (Step 2), ensuring the account index is built.  

2. **Indexing Before Mapping:** `index_accounts` must precede `map_lines` to assign reporting lines to source accounts.  
   - *Applicability:* Mandatory for mapping original postings to reporting lines.  
   - *Evidence:* Trajectory R06 completes `index_accounts` (Step 2) before `map_lines` (Step 3), producing `mapped_rows` as required.  

3. **Direct Publication of Mapped Rows:** Once `mapped_rows` is generated, `publish` can finalize the deliverable without intermediate aggregation.  
   - *Applicability:* Valid when the target output is explicitly `mapped_rows` and no further aggregation is needed.  
   - *Evidence:* Trajectory R06 publishes `mapped_rows` directly (Step 4) after mapping, bypassing `aggregate` and `store_totals`.  

**Unresolved Cases:**  
- **Expansion Tools (`expand_account`, `expand_period`, `expand_store`):** Not used in this instance, but their necessity depends on whether the starting stock includes expanded groups.  
  - *Tested:* Trajectory R06’s starting stock already includes `account_expanded`, `period_expanded`, and `store_expanded`, so expansions were unnecessary.  
  - *Untested:* If these groups are missing, expansions might be required, but this scenario is not validated here.  

- **Alternative Output Paths:** Aggregation (`store_totals`) is not required for this deliverable, but its use could be explored in other workflows.  
  - *Evidence Rules Out:* The terminal task success in R06 confirms `mapped_rows` suffices for the target, making aggregation redundant here.  

**Key Constraints:**  
- **Single-Use Processing:** Reapplying tools (e.g., `load_dictionary` after `index_accounts`) voids the candidate.  
- **Resource Efficiency:** The optimal 4-call sequence (R06) prioritizes minimal steps, avoiding redundant operations.  

**Caveats:**  
- This skill assumes the starting stock includes expanded groups. If not, `expand_*` tools may need to be added, though this is untested.  
- The sequence assumes the dictionary is unattached initially; if already attached, `load_dictionary` can be skipped, but this is not validated.  

**Trajectory Reference:**  
- **R06** demonstrates the validated workflow, with all steps contributing to the required `mapped_rows` output and publication acceptance.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill:  
**Sequence of Operations for Store Totals**  
To deliver `store_totals`, the following steps are required in this order:  
1. **`index_accounts`** (produces `account_index`)  
2. **`map_lines`** (produces `mapped_rows`)  
3. **`aggregate`** (produces `store_totals`)  
4. **`publish`** (submits the final output).  

**Observations Establish:**  
- The trajectory confirms that these steps are necessary to fulfill the work order's requirement for `store_totals` without voiding the candidate.  
- The initial missing outputs (`account_index`, `mapped_rows`, `store_totals`) are resolved sequentially, aligning with the tool dependencies.  
- The `aggregate` tool directly produces the required deliverable (`store_totals`) after mapping and indexing.  

**Untested Possibility vs. Rules Out:**  
- **Untested:** Alternative ordering of `expand_*` tools (e.g., expanding periods before accounts) might work in other cases, but this trajectory does not test it.  
- **Rules Out:** Operations like `load_dictionary` or `inspect` are not required here, as the starting_stock already includes `dictionary_attached` and the workflow proceeds without needing explicit inspection.  

**Alternative Explanations:**  
- If `expand_*` tools were missing, the workflow might fail, but the starting_stock includes all necessary expanded groups.  
- The success of this sequence does not generalize to all scenarios (e.g., different deliverables like `period_totals` might require additional steps).  

**Applicability:**  
Valid for work orders requiring `store_totals` when `account_index`, `mapped_rows`, and `store_expanded` are already available.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: **Expanding Store, Account, and Period Groups Enables Source Rows Publication**

**Supported Rules:**  
1. **Necessary Expansion Sequence:** To unlock `source_rows` (the required output), the worksheet must first expand the `store`, `account`, and `period` groups in any order. This is evidenced by trajectory **R08**, where expanding these groups sequentially (store → account → period) made `source_rows` available for publication.  
2. **Publication Dependency:** Once `source_rows` is available, `publish` can be used to submit the deliverable. Trajectory R08 confirms this, as publication was accepted after the three expansions.  

**Applicability:**  
- This rule applies when the target deliverable is `source_rows` and the starting_stock includes `account_index` and `dictionary_attached`.  
- It assumes the worksheet requires exposing hierarchical groups (store, account, period) to map and aggregate data.  

**Unresolved Cases:**  
- **Alternative Order:** While the trajectory expanded groups in the order store → account → period, the evidence does not confirm if other sequences (e.g., account → period → store) would also work.  
- **Missing Prerequisites:** If any of the three expansions fail (e.g., due to missing prerequisites), the skill does not account for recovery steps.  
- **Overlapping Dependencies:** If other tools (e.g., `map_lines`, `aggregate`) are required, this rule does not address their integration.  

**Evidence:**  
- Trajectory R08 shows that expanding `store`, `account`, and `period` groups (steps 1–3) enabled `source_rows` to appear in `available_outputs`, leading to a successful publication (step 4).  
- The terminal outcome confirms the deliverable was accepted with minimal calls (4), validating the efficiency of this sequence.  

**Excluded Possibilities:**  
- Skipping any of the three expansions (e.g., omitting `expand_period`) would prevent `source_rows` from being available, as observed in the trajectory.  
- Using tools like `map_lines` or `aggregate` before expansions would be redundant, as they depend on the expanded groups.  

This skill is provisional and should be tested against cases where hierarchical expansions differ or additional prerequisites exist.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: Dictionary Attachment and Publication  
**Supported Rule**: If the `dictionary_attached` output is missing, use `load_dictionary` to attach the account dictionary. Once `dictionary_attached` is available, publish the worksheet to fulfill the work order.  

**Applicability**:  
- **Required when**: The work order demands `dictionary_attached` as the deliverable (e.g., "Dictionary handoff").  
- **Triggers**: `dictionary_attached` is not in `available_outputs` initially or after prior operations.  
- **Validation**: The trajectory confirms `load_dictionary` produces `dictionary_attached` (step 3), enabling publication (step 4) with a successful outcome.  

**Unresolved Cases**:  
- **Alternative Paths**: If `dictionary_attached` is already present (e.g., from supplier input), `load_dictionary` would void the worksheet (per tool rules). This case is not tested here.  
- **Order Dependencies**: Expanding groups like `period_expanded` or `store_expanded` may be prerequisites for other tools, but this trajectory does not require them for the dictionary task.  

**Evidence Rules Out**:  
- Using `load_dictionary` after `dictionary_attached` is already present would void the worksheet.  
- Publishing before `dictionary_attached` is available would fail (not tested here but implied by tool constraints).  

**Caveat**: This rule applies to work orders explicitly requiring `dictionary_attached`. Other deliverables (e.g., `store_totals`) may need different steps.  

**Trajectory Reference**: `R09` (synthetic, optimal calls: 2, actual calls: 4).
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**Mapping Requires Prior Account Expansion, Indexing, and Period Expansion**  
- **Supported Rule**: To produce `mapped_rows`, the worksheet must first have `account_expanded`, `account_index`, and `period_expanded` outputs available. These steps are necessary for the `map_lines` tool to assign reporting lines.  
- **Applicability**: This sequence applies when the target deliverable is `mapped_rows` and the starting_stock includes `store_expanded` but not `source_rows` or `mapped_rows`.  
- **Unresolved Cases**: If `period_expanded` is already present (e.g., from prior steps or supplier inputs), `expand_period` may be skipped. However, this trajectory rules out omitting `account_expanded` or `account_index` as prerequisites for `map_lines`.  
- **Cited Evidence**: Trajectory R10 demonstrates that `expand_account`, `index_accounts`, and `expand_period` must precede `map_lines` to achieve `mapped_rows` and successful publication.  

### Observations:  
- **Confirmed**: The sequence `expand_account → index_accounts → expand_period → map_lines → publish` completes the task with 5 calls, meeting the required output `mapped_rows`.  
- **Rules Out**: Skipping `account_expanded` or `account_index` would fail `map_lines` (as these are prerequisites).  
- **Alternative Explanations**: If `source_rows` were already available, `map_lines` might bypass some expansions, but this trajectory does not test that scenario.  

This skill is valid for workflows requiring `mapped_rows` with the given toolset and starting conditions.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Account Expansion Prerequisites

**Supported Rule:**  
Expanding an account group (`expand_account`) requires the presence of `mapped_rows` or `source_rows` before execution. Attempting `expand_account` without these prerequisites results in a candidate void, as observed in trajectory R11.  

**Applicability:**  
This rule applies when the target deliverable includes `account_expanded`, and the worksheet lacks `mapped_rows` or `source_rows` at the time of invoking `expand_account`.  

**Unresolved Cases:**  
- The failure in R11 could stem from an untested possibility that `expand_account` depends on an unlisted prerequisite (e.g., a specific aggregation state).  
- The order of operations (e.g., `map_lines` before `expand_account`) remains unconfirmed, as the trajectory did not include `map_lines`.  

**Observations:**  
- Trajectory R11 failed at `expand_account` (step 4) with a candidate void, despite prior steps completing `load_dictionary`, `index_accounts`, and `inspect`.  
- The absence of `mapped_rows` or `source_rows` in the available outputs (`["base_worksheet", "dictionary_attached", "account_index"]`) suggests these were missing prerequisites.  

**Alternative Explanations:**  
- The `expand_account` tool might require an unmentioned dependency (e.g., a specific store or period group expansion).  
- The candidate void could result from a system constraint (e.g., duplicate operation attempts) rather than missing data.  

**Citation:**  
Trajectory R11 (step 4) demonstrates that `expand_account` fails without `mapped_rows` or `source_rows`, ruling out its execution in the absence of these outputs.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Avoiding Redundant Operations with Supplier Batches

**Supported Rules:**  
1. **Supplier Batch Presence:** If the base worksheet already contains the supplier's batch, applying the `index_accounts` tool will void the candidate and end the order. This is due to the single-use constraint, where operations already performed by the supplier are irreversible.  
2. **Prerequisite Dependency:** The `index_accounts` tool requires `mapped_rows` as a prerequisite. If `map_lines` is not executed before `index_accounts`, the operation will fail, leading to a void candidate.  

**Applicability:**  
- **Rule 1** applies when the supplier's batch is explicitly present in the `starting_stock` (e.g., `base_worksheet` or `store_expanded`).  
- **Rule 2** applies when the workflow skips steps like `map_lines`, leaving `mapped_rows` unproduced, which is critical for `index_accounts`.  

**Unresolved Cases:**  
- The trajectory does not confirm whether `mapped_rows` was missing or if the failure was solely due to the supplier's batch redundancy. This ambiguity leaves alternative explanations:  
  - **Possibility 1:** The supplier's batch already included the `account_index`, making `index_accounts` redundant.  
  - **Possibility 2:** The absence of `mapped_rows` (due to skipped `map_lines`) caused the failure, not the supplier's batch.  

**Observations from Trajectory R12:**  
- The `index_accounts` step voided the candidate, confirming that the operation was either redundant (supplier batch present) or missing prerequisites (e.g., `mapped_rows`).  
- The `starting_stock` included `base_worksheet` and `store_expanded`, but `source_rows` and `mapped_rows` were not explicitly confirmed as preexisting.  

**Actionable Guidance:**  
- Always inspect the worksheet's `available_outputs` before applying `index_accounts` to verify if `account_index` or `mapped_rows` are already present.  
- If the supplier's batch is present, prioritize checking for the required output (`account_index`) rather than reprocessing.  
- Ensure all prerequisites (e.g., `map_lines` → `mapped_rows`) are completed before invoking `index_accounts` to avoid voiding the candidate.  

**Citation:**  
Trajectory ID `R12` demonstrates the voiding of the candidate after `index_accounts` was applied, aligning with the rule that redundant operations on supplier batches are invalid. The failure could stem from either supplier redundancy or missing prerequisites, highlighting the need for explicit checks.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Period Expansion Prerequisites

**Supported Rules:**  
- **Expanding the period group (`expand_period`) is not valid unless the account group (`expand_account`) is expanded first.**  
  - *Observation:* In trajectory R13, attempting `expand_period` after `expand_store` caused a candidate void, suggesting dependencies on unmet prerequisites (e.g., account expansion).  
  - *Applicability:* This rule applies when the worksheet lacks an expanded account group, as `expand_period` fails without it.  

**Unresolved Cases:**  
- **Alternative dependency:** The period expansion might require mapping lines (`map_lines`) or indexing accounts (`index_accounts`) before expansion.  
  - *Evidence rules out:* The failure in R13 does not confirm this, as `map_lines` and `index_accounts` were not executed in the trajectory.  

**Untested Possibility:**  
- **Expanding period without store expansion:** Could `expand_period` succeed if `expand_store` is skipped?  
  - *Evidence rules out:* The void in R13 occurred after `expand_store` succeeded, indicating store expansion is not the sole issue.  

**Key Constraint:**  
- **Single example limitation:** This trajectory cannot establish an "always" or "never" rule for period expansion. Other contexts may yield different outcomes.  

**Actionable Guidance:**  
- Prioritize `expand_account` before `expand_period` to avoid voids. Reorder steps if period expansion fails, but validate prerequisites (e.g., account expansion, dictionary attachment) first.  

**Citation:** Trajectory R13 (step 4) demonstrates that `expand_period` voids the candidate when `expand_store` is already completed, implying unmet dependencies.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill:  
**Rule:** If the dictionary is already attached (as indicated by `dictionary_attached` in `starting_stock`), attempting to load it again will void the candidate.  
**Applicability:** This rule applies when the `load_dictionary` tool is used in an environment where `dictionary_attached` is already present in `starting_stock`.  
**Unresolved Cases:** The evidence does not confirm whether loading the dictionary again is valid in scenarios where `dictionary_attached` is not initially present.  
**Cited Trajectory:** Trajectory R14 demonstrates that loading `dictionary_attached` after it is already in `starting_stock` results in a voided candidate, ruling out redundant loading in this context.  

### Observations:  
- **Ruled Out:** `load_dictionary` is unnecessary if `dictionary_attached` is already available.  
- **Untested Possibility:** If `dictionary_attached` were absent from `starting_stock`, loading it might be valid, but this case does not confirm.  
- **Key Dependency:** The failure in R14 highlights the irreversibility of voiding a candidate, emphasizing the need to verify prerequisites before applying tools.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill:  
**Mapping Requires Source Rows**  
- **Supported Rule**: The `map_lines` tool requires `source_rows` as a prerequisite. Its failure in trajectory R15 (step 4) confirms this dependency, as the operation was voided without `source_rows`.  
- **Observations**:  
  - Trajectory R15's step 4 failed when `map_lines` was applied, indicating a missing prerequisite (`source_rows`).  
  - The initial `starting_stock` did not include `source_rows`, and no tool in the provided list produces it.  
- **Unresolved Case**: If `source_rows` are implicitly generated by an unlisted tool or the base worksheet, the dependency might be incomplete. However, the evidence rules out `map_lines` being usable without it in this context.  
- **Applicability**: This rule applies when `map_lines` is needed, ensuring `source_rows` are available before invocation.  

**Citation**: Trajectory R15 (step 4) demonstrates that `map_lines` cannot proceed without `source_rows`, invalidating its use in the absence of this output.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Index Accounts Before Mapping Lines**

**Supported Rules:**  
1. **Prerequisite Dependency:** `index_accounts` must be executed before `map_lines` to avoid candidate voiding.  
   - *Observation:* In trajectory R16, `map_lines` failed with a candidate void after `index_accounts` was omitted. This rules out the possibility of mapping without the account index.  
   - *Applicability:* Valid when `map_lines` is required and `account_index` is a missing prerequisite.  

2. **Order of Operations:** Expansions (`expand_account`, `expand_period`, `expand_store`) and dictionary loading (`load_dictionary`) can precede indexing but are not strictly required for mapping.  
   - *Observation:* Trajectory R16 successfully expanded `period_expanded` and loaded the dictionary before failing at `map_lines`. This preserves alternative explanations (e.g., expansions/dictionary might be optional for mapping).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `map_lines` succeed without `index_accounts` in other contexts (e.g., if source rows already contain mapped keys)?  
- **Evidence Rules Out:** The failure in R16 confirms that `index_accounts` is necessary for `map_lines` in this instance.  

**Caveats:**  
- A single failure (R16) does not establish a universal "always" rule. Other workflows might bypass `index_accounts` if source data is pre-mapped.  
- `aggregate` (for `store_totals`) remains untested in this trajectory, as the task terminated before its execution.  

**Citation:** Trajectory R16 (step 4) voids the candidate during `map_lines` due to missing `account_index`, confirming the dependency.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**When the required output is `mapped_rows`, apply `map_lines` after `index_accounts` and avoid `aggregate` unless store totals are explicitly needed.**  

### Observations:  
- **Rule Establishes:** The trajectory failed when `aggregate` was applied prematurely, as it produces `store_totals` (not `mapped_rows`). The required output (`mapped_rows`) is generated by `map_lines`, which was not executed in this case.  
- **Evidence Rules Out:** Using `aggregate` when `mapped_rows` is the target output leads to a voided candidate (step 4). This confirms that `aggregate` is irrelevant to the deliverable and its application here was a misstep.  
- **Unresolved Case:** The trajectory did not execute `map_lines`, so the necessity of `map_lines` for `mapped_rows` remains untested in this instance. However, the failure of `aggregate` and the presence of `index_accounts` (a prerequisite for `map_lines`) suggest `map_lines` is the correct tool for the task.  

### Alternative Explanations:  
- **Untested Possibility:** If `mapped_rows` could be derived without `map_lines` (e.g., via another tool), but the toolset does not support this.  
- **Rule Applicability:** This skill applies only when the deliverable explicitly requires `mapped_rows` and `index_accounts` has already been completed.  

**Cited Trajectory:** R17 (failed due to incorrect use of `aggregate` instead of `map_lines`).
</trajectory_skill>

<trajectory_skill id="R18">


### Skill: Period Expansion Requirement  
**Rule:** To satisfy the "period_expanded" requirement, the `expand_period` tool must be applied **before** `publish`.  
**Applicability:** This rule applies when the target deliverable explicitly requires materializing period keys (e.g., via `period_expanded`).  
**Unresolved Cases:** If `period_expanded` is not generated, publication fails regardless of other outputs.  
**Evidence:**  
- Trajectory R18 failed to produce `period_expanded`, leading to a rejected publication.  
- Expanding `store` and `account` alone (steps 2–3) was insufficient.  
**Alternative Explanations:**  
- Missing prerequisites (e.g., `source_rows` or `mapped_rows`) could also invalidate publication, but this case rules out such dependencies as the failure was explicitly tied to the absence of `period_expanded`.  
**Tested Possibility:** Applying `expand_period` would resolve the missing output.  
**Untested Possibility:** Other tools (e.g., `aggregate`, `map_lines`) might indirectly affect period key materialization, but the evidence does not confirm this.  

**Citation:** Trajectory R18 (step 4) confirms that `period_expanded` is a mandatory output for publication success.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Publication Requires Completion of All Required Outputs**

**Supported Rules:**  
1. **Publication Dependency:** The `publish` tool can only succeed if the required output (`account_index`) is present in `available_outputs`.  
   - *Applicability:* Validated by trajectory R19, where publication failed due to absence of `account_index`.  
   - *Unresolved Cases:* If multiple outputs are required, the skill assumes all must be completed before publication.  

2. **Order of Operations:** Critical processing steps (e.g., `index_accounts`) must precede `publish`.  
   - *Applicability:* Trajectory R19 omitted `index_accounts`, directly causing the failure.  
   - *Unresolved Cases:* If a tool’s output is optional, its absence might not invalidate publication.  

**Observations:**  
- **Rules Out:** Premature `publish` (step 4 in R19) without `account_index` or `dictionary_attached`.  
- **Untested Possibility:** Could `inspect` alone suffice to verify output availability? The trajectory’s failure suggests no.  

**Alternative Explanations:**  
- The `account_index` might depend on additional tools (e.g., `load_dictionary`) not executed in R19.  
- The `source_rows` might be a prerequisite for `index_accounts`, which was skipped.  

**Caveat:** A single failure does not confirm an "always" rule. Further evidence is needed to validate dependencies.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill:  
**"When the required output is not explicitly generated by a tool, verify if an intermediate step inadvertently creates it, but prioritize tools that directly produce the target output."**

### Observations:  
1. **Supported Rule**: The trajectory attempted to generate `source_rows` (the required output) via `expand_period`, which does not produce it per its tool description. This suggests an untested possibility that `expand_period` might generate `source_rows` indirectly, but the evidence does not confirm this.  
2. **Evidence Rules Out**: The `map_lines` tool produces `mapped_rows`, not `source_rows`, and no other tool in the sequence explicitly generates `source_rows`. The initial `starting_stock` did not include `source_rows`, and it only appeared in `available_outputs` after `expand_period`, which contradicts its tool description.  
3. **Unresolved Case**: The trajectory’s publication failure indicates that `source_rows` was not fully processed or validated. The correct submission was false, implying the required output was either missing or improperly formed.  

### Applicability:  
This skill applies when a required output is absent from the tool’s documented production list. It advises verifying intermediate steps for unintended side effects while prioritizing direct generation methods.  

### Citation:  
Trajectory **R20** shows `source_rows` appearing in `available_outputs` after `expand_period`, which does not produce it. This highlights an untested possibility, but the evidence rules out proper generation via documented tools.
</trajectory_skill>