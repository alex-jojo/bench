<trajectory_skill id="R01">


### Provisional Skill: Period Expansion for Handoff

**Supported Rule**:  
When the required output is `period_expanded` (as in work order *ledger-r08-training-01*), the necessary action is to apply `expand_period` to materialize the period key. This fulfills the deliverable directly, as observed in trajectory **R01** (steps 2–4).

**Applicability**:  
- **Established by observations**: The successful use of `expand_period` produced `period_expanded`, which was accepted by publication (step 4, terminal `task_success`: true).  
- **Untested possibilities**: Other expansions (e.g., `expand_account`, `expand_store`) or processing steps (e.g., `map_lines`, `aggregate`) were not required here but remain plausible in different contexts.  
- **Evidence rules out**: No need for `index_accounts`, `load_dictionary`, or `map_lines` in this specific case, as the deliverable was met without them.

**Unresolved Cases**:  
- This example does not confirm that `expand_period` is universally sufficient for all "period key materialization" tasks. Alternative paths (e.g., combining with `map_lines` or `aggregate`) might be valid in other configurations.  

**Cited Trajectory**:  
- **R01**: `expand_period` completed the required output, enabling successful publication.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Account Expansion for Materialization

**Supported Rule:**  
To meet a work order requiring `account_expanded` as the deliverable, the `expand_account` tool must be applied **after** ensuring no prior processing voids the candidate. This action directly produces the required output and enables successful publication.

**Applicability:**  
- **Observed Conditions:** In trajectory R02, `expand_account` was executed successfully, producing `account_expanded` (available in `available_outputs` post-step 3). This fulfilled the required output, allowing publication.  
- **Resource Context:** The initial `starting_stock` included `account_index`, which may have been prerequisite for `expand_account` (though not explicitly stated in tool dependencies).  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `expand_period` or other expansions are strictly required for `account_expanded` (trajectory R02 included `expand_period` but it was not listed in `required_output`).  
- **Ruled Out:** No evidence supports that `expand_period` is necessary for this specific deliverable. Its execution in R02 did not affect the success of `expand_account` or publication.  

**Alternative Explanations Preserved:**  
- The `expand_period` step in R02 may have been redundant or part of a broader workflow not constrained by this task’s requirements.  
- The `inspect` step (step 1) confirmed initial state but did not alter the required path.  

**Trajectory Evidence Cited:**  
- R02: `expand_account` (step 3) produced `account_expanded`, which was confirmed in `available_outputs` and led to `publication_accepted` (step 4).  
- R02’s `terminal` data shows `new_required_outputs_completed` = 2 (including `account_expanded`), confirming its sufficiency.  

**Note:** A single trajectory cannot confirm universal rules (e.g., "never expand_period for account tasks"), but establishes that `expand_account` is a critical, testable step for this deliverable.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Expand Store Group for Store Key Materialization

**Supported Rule:**  
To materialize the store key on the worksheet (i.e., achieve the `store_expanded` output), **expand_store** must be applied. This is evidenced by trajectory **R03**, where `expand_store` was the final operation before successful publication. The observation confirmed `store_expanded` was available in `available_outputs` after this step, satisfying the work order's required deliverable.

**Applicability:**  
This rule applies when the target is to expose store-level grouping keys (e.g., for handoff or aggregation). The trajectory shows that no prior mapping, indexing, or aggregation was required to achieve `store_expanded`, as the expansion directly produced the output.

**Unresolved Cases:**  
- **Untested Possibilities:** Could `expand_account` or `expand_period` alone suffice if the store key is indirectly derivable from account/period groupings? (Not ruled out by this evidence.)  
- **Constraints:** The rule assumes no prerequisites (e.g., `source_rows` or `account_index`) are required for `expand_store`. Trajectory R03 did not test this, as `source_rows` appeared post-`expand_store` but was unused.  

**Cited Evidence:**  
- Trajectory R03: `expand_store` → `store_expanded` in `available_outputs` (Step 3).  
- Publication succeeded immediately after (Step 4), confirming `store_expanded` met the deliverable.  

**Alternative Explanations Preserved:**  
Other paths (e.g., mapping lines first, then expanding) might also work but were not tested here. This skill focuses on the direct expansion method validated by the trajectory.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule:**  
When the required output is `dictionary_attached` and it is not already present in the worksheet, the `load_dictionary` tool must be executed to fulfill the work order target of attaching the account dictionary. This action is confirmed by the trajectory where `load_dictionary` successfully produced `dictionary_attached` (Step 2), enabling subsequent publication (Step 4).

**Applicability:**  
This rule applies to work orders explicitly requiring `dictionary_attached` as a deliverable, with no prior presence of the output in the worksheet. The trajectory (R04) demonstrates that inspecting the worksheet first (Step 1) confirms the absence of `dictionary_attached`, making `load_dictionary` the necessary and minimal step.

**Untested Possibilities:**  
- Whether `load_dictionary` could be skipped if `dictionary_attached` were already present via a different method (e.g., supplier batch).  
- If alternative tools (e.g., `index_accounts`) could indirectly enable dictionary attachment in other contexts.  

**Evidence-Ruled-Out Cases:**  
- Using any tool other than `load_dictionary` to produce `dictionary_attached` (no other tool in the interface generates this output).  
- Proceeding to publish without first attaching the dictionary (trajectory shows publication failed in earlier steps when `dictionary_attached` was missing).  

**Unresolved Cases:**  
- Whether `load_dictionary` requires prerequisites (e.g., a preloaded dictionary file) not mentioned in the trajectory.  
- Scenarios where `dictionary_attached` is conditionally required based on other worksheet states.  

**Trajectory Reference:**  
- R04: `load_dictionary` (Step 2) successfully produced `dictionary_attached`, enabling publication (Step 4).  
- Initial inspection (Step 1) confirmed `dictionary_attached` was missing, establishing the need for this action.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Map Lines After Dictionary Load and Store Expansion**

**Supported Rules**  
- **Prerequisite Sequence**: To produce `mapped_rows`, first attach the account dictionary (`load_dictionary`) and expand the store group (`expand_store`) to expose `source_rows`.  
- **Output Dependency**: `map_lines` requires `source_rows` (from `expand_store`) and the dictionary (`dictionary_attached` from `load_dictionary`).  
- **Publication Trigger**: Once `mapped_rows` is available, `publish` completes the task.  

**Applicability**  
- This sequence applies when the starting stock includes `account_expanded`, `period_expanded`, and `account_index` (as in this case).  
- `expand_store` is critical to unlock `source_rows`, which is a direct prerequisite for `map_lines`.  

**Unresolved Cases**  
- **Untested Possibility**: Could `expand_account` or `expand_period` ever be required if starting stock lacks `account_expanded`/`period_expanded`? (Not ruled out here.)  
- **Alternative Explanation**: If `source_rows` were already present in starting_stock, `expand_store` might be skipped.  

**Evidence from Trajectory R05**  
- `load_dictionary` (step 1) and `expand_store` (step 2) enabled `map_lines` (step 3) to generate `mapped_rows`.  
- The evidence rules out needing `aggregate` or `index_accounts` here, as the task did not require `store_totals` or a new account index.  

**Note**: A single trajectory cannot confirm this sequence as universally optimal, but it aligns with the observed dependencies in this case.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Index Accounts, Load Dictionary, Map Lines, Publish**

**Supported Rules**  
- To deliver `mapped_rows`, **index_accounts** must first be applied to link source accounts to supplier records, followed by **load_dictionary** to attach the account dictionary. Only then can **map_lines** assign reporting lines to postings.  
- **Publish** completes the order once `mapped_rows` is available.  

**Applicability**  
- This sequence applies when `account_index` and `dictionary_attached` are missing from the worksheet. The initial `starting_stock` included `source_rows` but not the required index or dictionary.  

**Unresolved Cases**  
- If `account_index` or `dictionary_attached` are already present (e.g., preloaded by the supplier), skipping **index_accounts** or **load_dictionary** might be valid. This trajectory does not test such scenarios.  
- The necessity of expanding groups (e.g., `expand_account`) was not required here, as `account_expanded` was already in `starting_stock`.  

**Evidence**  
- Trajectory **R06** successfully achieved `mapped_rows` by applying **index_accounts** → **load_dictionary** → **map_lines** → **publish** (4 steps, optimal).  
- Observations confirm `mapped_rows` became available after **map_lines** (step 3), enabling publication.  

**Alternative Explanations**  
- If `account_index` or `dictionary_attached` were preloaded, this sequence could be shortened. However, the evidence here rules out skipping these steps when they are explicitly missing.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill:  
**When the target deliverable is `store_totals` and initial_stock includes `account_expanded`, `period_expanded`, `store_expanded`, and `source_rows`, the required sequence is:**  
1. **Load the account dictionary** (`load_dictionary`) to attach the dictionary.  
2. **Map source rows to reporting lines** (`map_lines`) to generate `mapped_rows`.  
3. **Aggregate mapped rows** (`aggregate`) to produce `store_totals`.  
4. **Publish** the worksheet.  

**Observations from trajectory R07:**  
- The initial_stock already included expanded groups (`account_expanded`, `period_expanded`, `store_expanded`) and `source_rows`, eliminating the need for expansion steps.  
- `load_dictionary`, `map_lines`, and `aggregate` were sufficient to fulfill the deliverable, as confirmed by the successful publication.  
- The `account_index` (from initial_stock) and `dictionary_attached` (from `load_dictionary`) enabled proper mapping and aggregation.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** Expansion steps (`expand_account`, `expand_period`, `expand_store`) are unnecessary *here* because the initial_stock already provided the required expanded groups.  
- **Untested:** Whether alternative orders (e.g., `index_accounts` before `map_lines`) or skipped steps (e.g., reusing existing `mapped_rows`) could achieve the same result.  

**Limitations:**  
- This sequence assumes initial_stock includes expanded groups and `source_rows`. If not, expansion or preprocessing steps may be required.  
- A single trajectory cannot confirm this as an "always" rule; other cases may require different dependencies.  

**Alternative Explanations:**  
- The success might depend on the `account_index` being preloaded in initial_stock, which was not explicitly tested here.  
- The `aggregate` step’s grouping keys (not specified in the trajectory) could vary by use case.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expand Period, Account, and Store Groups to Unlock Source Rows

**Observations from Trajectory R08**  
- Expanding `period`, `account`, and `store` groups (via `expand_period`, `expand_account`, `expand_store`) sequentially made `source_rows` available in the worksheet.  
- Publication succeeded only after these expansions, confirming that `source_rows` is a prerequisite for the deliverable.  
- The order of expansions was `expand_period` → `expand_account` → `expand_store`, but reordering may be permissible (as "independent legal operations may be reordered" per instructions).  

**Supported Rules**  
1. **Necessary Expansions**: To generate `source_rows`, all three groups (`period`, `account`, `store`) must be expanded.  
   - Evidence: `source_rows` appeared only after all three expansions were completed.  
2. **Publication Dependency**: `source_rows` must be present in `available_outputs` for publication to succeed.  
   - Evidence: Trajectory R08 published successfully after `source_rows` became available.  

**Untested Possibilities**  
- Could a subset of expansions (e.g., `expand_store` alone) suffice?  
  - **Ruled Out**: In this case, `source_rows` did not appear until all three expansions were completed.  
- Could a different expansion order achieve the same result?  
  - **Unresolved**: The evidence does not test alternative sequences (e.g., `expand_store` first).  

**Alternative Explanations**  
- The `source_rows` might depend on interactions between expanded groups (e.g., period-store-account relationships).  
- The `base_worksheet` might already contain `source_rows`, but they were hidden until expansions unlocked them.  

**Applicability**  
This skill applies to tasks requiring `source_rows` as a deliverable, assuming similar dependencies on group expansions. Further testing is needed to confirm generalizability.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Account Index Handoff Workflow

**Supported Rule:**  
To generate the `account_index` output, **expand the store group** (`expand_store`) to expose `source_rows`, then apply `index_accounts`. This sequence was successfully executed in trajectory **R09**, where `expand_store` (Step 2) provided `source_rows`, enabling `index_accounts` (Step 3) to produce the required `account_index` for publication.

**Applicability:**  
- **Required Prerequisite:** `source_rows` must be available before invoking `index_accounts`. The trajectory confirms that `expand_store` is a valid method to expose `source_rows` when they are not in the initial `starting_stock`.  
- **Publication Condition:** The presence of `account_index` (produced by `index_accounts`) is sufficient to meet the deliverable target, as demonstrated by the accepted `publish` action (Step 4).

**Unresolved Cases:**  
- **Untested Alternatives:**  
  - Could `source_rows` be obtained via other means (e.g., `expand_account` or `expand_period`)? The trajectory does not test this.  
  - Is `index_accounts` dependent on other outputs like `dictionary_attached` or `mapped_rows`? The trajectory does not confirm this.  
- **Evidence-Ruled-Out Possibilities:**  
  - Calling `index_accounts` **without** `source_rows` is invalid. The trajectory shows that `index_accounts` succeeds only after `expand_store` provides `source_rows`, and the system enforces that processing steps with missing prerequisites void the candidate (per `common_instructions`).  

**Trajectory Cited:**  
- **R09** (Steps 2–4): `expand_store` → `index_accounts` → `publish` (accepted).  

This skill emphasizes the dependency chain for `account_index` but preserves alternative pathways not tested in this instance.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Account and Store Expansion for Mapping**

**Supported Rule**:  
To produce `mapped_rows` (the required deliverable), expand the account group (`expand_account`) and store group (`expand_store`) first, then load the account dictionary (`load_dictionary`), and finally apply `map_lines`. Publication is valid once `mapped_rows` is available.  

**Applicability**:  
This sequence worked in **trajectory R10** where:  
- `account_expanded` and `store_expanded` were prerequisites for `map_lines` (observed in steps 1–3).  
- `dictionary_attached` was required before mapping (step 2).  
- `source_rows` (from `expand_store`) were necessary for `map_lines` to operate.  

**Unresolved Cases**:  
- **Untested**: Whether `expand_period` or `index_accounts` could be omitted in other scenarios (not needed here as `period_expanded` was in starting_stock and `account_index` was preloaded).  
- **Evidence Rules Out**: The need for `index_accounts` in this case, as `account_index` was already present in starting_stock.  

**Alternative Explanations**:  
- If `account_index` were missing, `index_accounts` might be required before `expand_account`.  
- The order of `expand_account` and `expand_store` might vary if dependencies differ.  

**Trajectory Evidence**:  
- R10: Steps 1–5 confirmed the sequence `expand_account` → `load_dictionary` → `expand_store` → `map_lines` → `publish` succeeded with 5/5 calls.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Expose Account Groups Before Expansion

**Supported Rule**:  
To successfully apply `expand_account`, an *exposed account group* must exist on the worksheet. The operation fails irreversibly if no such group is available, as seen in trajectory **R11** (step 4). This is evidenced by the `candidate_void` outcome after calling `expand_account`, despite prior completion of `index_accounts` and `load_dictionary`.

**Applicability**:  
This rule applies when the worksheet lacks an explicitly exposed account group. The failure in R11 suggests that `expand_account` depends on pre-existing structural exposure, not just indexed or dictionary-attached data.

**Unresolved Cases**:  
- Whether `index_accounts` or `load_dictionary` indirectly exposes groups (not tested here).  
- If other tools (e.g., `map_lines`, `aggregate`) could create or expose groups implicitly.  

**Observations**:  
- In R11, `expand_account` was called after `index_accounts` and `load_dictionary`, but the operation voided the candidate. This rules out missing prerequisites like `account_index` or `dictionary_attached` as the cause.  
- The error implies the absence of an *exposed* account group, which is not guaranteed by the prior steps.  

**Alternative Explanations**:  
- The worksheet might have required a different order of operations (e.g., expanding before indexing).  
- The "exposed account group" might be a supplier-provided structure not generated by the tools listed.  

**Trajectory Reference**:  
- **R11**: `expand_account` failed with `candidate_void` despite available `account_index` and `dictionary_attached`, confirming the need for an exposed group.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Prerequisites

**Observations Establish:**  
- The `load_dictionary` tool **fails** when invoked without prior completion of `account_index` or `mapped_rows`, as evidenced by the void in trajectory R12.  
- The required output `dictionary_attached` was never produced in this case, despite the tool being called.  
- The failure occurred **after** expanding accounts and stores but **before** any indexing or mapping steps, suggesting these steps may be prerequisites for dictionary attachment.  

**Untested Possibility vs. Ruled Out:**  
- **Ruled Out:** Directly calling `load_dictionary` without first building an `account_index` or `mapped_rows` is invalid (per this case).  
- **Untested:** Whether alternative prerequisites (e.g., `aggregate` or `expand_period`) could enable `load_dictionary` success.  

**Applicability & Alternatives:**  
- This rule applies to tasks requiring dictionary handoff, where `load_dictionary` must follow `index_accounts` or `map_lines`.  
- Alternative explanations exist (e.g., dictionary file corruption), but the evidence here points to missing dependencies.  

**Trajectory Reference:**  
- Trajectory R12 (steps 1–4) demonstrates failure due to missing prerequisites for `load_dictionary`.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Store Expansion Prerequisites

**Supported Rule**:  
To produce `store_expanded`, prerequisite steps like `expand_account` or `map_lines` must be completed before attempting `expand_store`. The trajectory shows that `expand_store` failed (voided the candidate) when attempted after `expand_period`, suggesting incomplete dependencies.

**Applicability**:  
- **Confirmed**: `expand_store` cannot be applied directly after `expand_period` in this context. The voided attempt (Step 4) confirms that missing prerequisites (e.g., account indexing or mapping) invalidates the operation.  
- **Untested Alternative**: `expand_account` or `map_lines` might be required first to unlock `store_expanded`. These steps were not attempted in this trajectory.  

**Unresolved Cases**:  
- Whether `load_dictionary` (which attaches an account dictionary) is a prerequisite for `expand_store` remains untested.  
- The role of `account_index` (already in starting_stock) in enabling `store_expanded` is unclear.  

**Observations**:  
- Trajectory R13: `expand_store` failed after `expand_period` (Step 4), with `available_outputs` lacking `account_expanded` or `mapped_rows`.  
- `expand_period` alone (Step 2) did not suffice to meet the `store_expanded` target.  

**Actionable Insight**:  
Prioritize `expand_account` or `map_lines` before `expand_store` to satisfy dependencies. Avoid assuming `expand_period` alone enables store expansion.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Reuse Supplied Outputs and Avoid Redundant Processing

**Supported Rules:**  
- **Reuse existing outputs** (e.g., `account_index` in starting_stock) to avoid voiding the candidate.  
- **Avoid applying operations with missing prerequisites** (e.g., `index_accounts` was redundant here, as `account_index` was already supplied).  
- **Prioritize mapping and expansion** to generate required outputs like `source_rows` (e.g., `map_lines` or expanding `store`/`account` groups may be necessary).  

**Applicability:**  
- When `account_index` is already in starting_stock, skip `index_accounts`.  
- If `source_rows` is required but missing, check if `map_lines` or expansions (e.g., `expand_store`, `expand_account`) are needed.  

**Unresolved Cases:**  
- Trajectory **R14** failed after voiding the candidate by applying `index_accounts` redundantly. The evidence rules out reindexing when `account_index` is already present.  
- Untested possibilities include whether expanding `store` or `account` groups (instead of `period`) or using `map_lines` could generate `source_rows` directly.  

**Observations from R14:**  
- `inspect` confirmed `account_index` was available initially.  
- `expand_period` added `period_expanded` but did not address the missing `source_rows`.  
- Applying `index_accounts` triggered a void, ending the order prematurely.  

**Alternative Explanations:**  
- The required `source_rows` might be generated via `map_lines` (if `source_rows` is a mapping output) or by expanding nested groups. This trajectory did not test these paths.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Prerequisite Validation for Mapping Operations

**Supported Rule:**  
The `map_lines` tool requires the presence of `source_rows` as a prerequisite. This is inferred from the trajectory where attempting `map_lines` without `source_rows` in available outputs caused a permanent candidate void (observed in step 4 of R15). The tool's description states it replaces `source_rows` with `mapped_rows`, implying dependency.

**Applicability:**  
Before invoking `map_lines`, verify `source_rows` exists in available outputs. If absent, prior steps must generate it (e.g., via expansion tools or supplier inputs). In R15, `source_rows` was missing, rendering `map_lines` inapplicable.

**Unresolved Cases:**  
- Whether `source_rows` can be generated by untested tools (e.g., `expand_store` or `expand_period` not explicitly mentioned in starting_stock).  
- If `source_rows` is implicitly provided by the supplier's batch but not listed in starting_stock (possible but unconfirmed).

**Evidence Rules Out:**  
Using `map_lines` without `source_rows` (as in R15) is invalid and voids the candidate.  

**Alternative Explanations Preserved:**  
- `source_rows` might be generated by an untested expansion step (e.g., `expand_store`).  
- The supplier's batch might include `source_rows` but it was not explicitly listed in starting_stock.  

**Trajectory Reference:**  
- R15: `map_lines` failed due to missing `source_rows` (step 4).  
- `source_rows` was not in initial `starting_stock` or available_outputs.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Prerequisite Validation for Indexing and Mapping

**Supported Rule**:  
Before applying `index_accounts` or `map_lines`, ensure the account dictionary is attached via `load_dictionary`. This is critical because `index_accounts` depends on the dictionary to link source accounts to supplier keys, and `map_lines` requires a valid account index to assign reporting lines.

**Applicability**:  
- **Required Dependency**: `load_dictionary` must precede `index_accounts` and `map_lines`.  
- **Observation Evidence**: In trajectory R16, `index_accounts` was applied without `dictionary_attached`, leading to a failed `map_lines` step (which voided the candidate). This suggests the dictionary is necessary for valid account indexing and subsequent mapping.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `index_accounts` succeed without `load_dictionary` if the supplier batch already contains implicit dictionary mappings? The evidence does not rule this out.  
- **Alternative Explanation**: The failure at `map_lines` might also stem from missing `source_rows` or incomplete `account_expanded` data, though `source_rows` were present after `expand_store`.  

**Actionable Insight**:  
Always inspect available outputs and prerequisites (e.g., via `inspect`) before applying `index_accounts` or `map_lines`. If `dictionary_attached` is missing, prioritize `load_dictionary` to avoid voiding the candidate.  

**Trajectory Reference**:  
- R16: `map_lines` failed after `index_accounts` (no `dictionary_attached`), confirming the dependency.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Mapping for Reporting Lines

**Supported Rule**:  
When the deliverable requires assigning a reporting line to each source account (`mapped_rows`), the critical step is to apply `map_lines` after ensuring `source_rows` and `dictionary_attached` are available. This is supported by the trajectory's starting stock (`source_rows` present) and the required output (`mapped_rows`). The failure in trajectory **R17** occurred because `aggregate` was used prematurely, which produces `store_totals`—an output unrelated to the deliverable. This action voided the candidate, confirming that aggregation is unnecessary here.

**Applicability**:  
This rule applies when the target is explicitly `mapped_rows` and the worksheet already contains `source_rows`. The `load_dictionary` step (which produces `dictionary_attached`) is a prerequisite for `map_lines`, as the dictionary likely maps accounts to reporting lines.

**Unresolved Cases**:  
- Whether `expand_account`, `expand_period`, or `expand_store` are required if their expanded outputs are already in the starting stock (as in R17).  
- If `index_accounts` (producing `account_index`) is needed before `map_lines` (not tested in R17).  

**Evidence Rules Out**:  
Using `aggregate` to produce `store_totals` when the deliverable is `mapped_rows` (as in R17, where this caused a void).  

**Alternative Explanations**:  
The agent might have misinterpreted the deliverable as requiring aggregation (e.g., if store-level totals were mistakenly assumed). However, the task success metric explicitly links `mapped_rows` to the correct output, ruling out this possibility in this case.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Expand Store Group for Store Key Materialization

**Supported Rule**:  
To fulfill a work order requiring `store_expanded` (e.g., "Store handoff"), the `expand_store` tool must be applied to open the store group. This is necessary because the required output `store_expanded` is explicitly produced only by `expand_store` and is not generated by other operations like `expand_account` or `expand_period`.

**Applicability**:  
- **Observed Case (Trajectory R18)**: The publication failed because `store_expanded` was missing from `available_outputs` despite completing `expand_account` and `expand_period`. This confirms that `expand_store` is a prerequisite for the deliverable.  
- **Untested Possibility**: Could `store_expanded` be derived indirectly (e.g., via aggregation or mapping)? The evidence does not rule this out, but the task explicitly requires `store_expanded`, and no other tool produces it.  

**Unresolved Cases**:  
- Whether `expand_store` is always required for `store_expanded` (this instance confirms it, but other configurations might exist).  
- If `store_expanded` could be inferred from `store_totals` (produced by `aggregate`), though this is not supported by the tool descriptions.  

**Actionable Insight**:  
In tasks targeting `store_expanded`, prioritize `expand_store` before publication. The failure in R18 demonstrates that incomplete expansion of the store group voids the deliverable, even if other expansions (account/period) are completed.  

**Cited Evidence**:  
- Trajectory R18: `available_outputs` after steps included `account_expanded` and `period_expanded` but not `store_expanded`, leading to rejected publication.  
- Tool descriptions: Only `expand_store` produces `store_expanded`.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule:**  
When the deliverable requires `dictionary_attached`, prioritize using the `load_dictionary` tool immediately, without prior expansion of account/period/store groups. The trajectory shows that expanding groups (e.g., `expand_store`) does not contribute to attaching a dictionary and may delay fulfilling the required output.

**Applicability:**  
- **Observations:** In trajectory R19, the required output `dictionary_attached` was missing despite expansions of `store`, `account`, and `period`. The `load_dictionary` tool was not used, and publication failed because the required output was unmet.  
- **Evidence Rules Out:** Expanding groups (store, account, period) is unnecessary for attaching a dictionary. The `load_dictionary` tool is the only path to `dictionary_attached`.  
- **Untested Possibility:** Whether `load_dictionary` requires prerequisite steps (e.g., `index_accounts` or `inspect`) is unresolved.  

**Unresolved Cases:**  
- Whether `load_dictionary` depends on other operations (e.g., `index_accounts`) remains untested in this trajectory.  
- No evidence confirms if expansions are ever required for dictionary attachment in other contexts.  

**Actionable Insight:**  
For tasks targeting `dictionary_attached`, bypass expansion steps and directly invoke `load_dictionary` to avoid redundant operations.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Mapping Source Rows for Deliverable Compliance

**Supported Rules and Observations:**  
- **Mapping prerequisite:** The `map_lines` tool must be applied after expanding account/store groups and loading the dictionary to assign reporting lines to postings. This step produces `mapped_rows`, which replaces `source_rows` as per the instruction: *"Mapping replaces source_rows with mapped_rows."*  
- **Publication timing:** Publication must occur **after** `mapped_rows` are generated (step 4 in trajectory R20). In the failed case, publication was attempted after aggregation (step 6), which is irrelevant to the deliverable requiring "source postings per row" (i.e., `mapped_rows` likely fulfills this).  
- **Unnecessary aggregation:** The `aggregate` tool (step 5) produces `store_totals` but does not contribute to the deliverable of individual source postings. This step was untested for relevance and likely wasted work units.  

**Applicability:**  
- **Required sequence:** `load_dictionary` → `expand_account` → `expand_store` → `map_lines` → `publish`.  
- **Untested possibility:** Whether `source_rows` (available in step 3) could directly satisfy the deliverable without mapping.  
- **Evidence rules out:** Aggregation (`aggregate`) as a required step for this deliverable.  

**Unresolved Cases:**  
- The exact definition of "source postings per row" (whether `source_rows` or `mapped_rows` is acceptable) is ambiguous. Trajectory R20 shows `source_rows` was available early but publication failed, implying `mapped_rows` may be the true deliverable.  

**Cited Trajectory:**  
- **R20:** `map_lines` (step 4) produced `mapped_rows`, but publication failed after aggregation (step 6). The `source_rows` output was present in step 3 but not used for successful publication.
</trajectory_skill>