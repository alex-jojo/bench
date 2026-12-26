<trajectory_skill id="R01">


### Provisional Skill: Store Expansion for Required Output

**Supported Rule:**  
If the required deliverable is `store_expanded`, perform `expand_store` to generate the necessary output. This action directly produces the target output without requiring intermediate steps like mapping or aggregation.  

**Applicability:**  
- Observed in trajectory **R01**, where `expand_store` was applied to fulfill the `store_expanded` requirement.  
- Confirmed that `expand_store` is a valid, minimal-step solution when the target output matches the expansion action.  

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative paths (e.g., using `map_lines` or `aggregate` first) might also generate `store_expanded` under different configurations. These are not ruled out by this evidence.  
- **Dependencies:** No evidence confirms whether `expand_store` requires prerequisites like `load_dictionary` or `index_accounts` in this specific case.  

**Observations from R01:**  
- `expand_store` successfully produced `store_expanded` (available_outputs after Step 2).  
- Publication succeeded immediately after expansion, indicating the output met the deliverable criteria.  

**Limitations:**  
A single example cannot establish that `expand_store` is universally required for `store_expanded`. Other scenarios might involve additional steps or dependencies.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Expand Store Before Account When Required

**Observations from Trajectory R02:**  
- The required output `account_expanded` was achieved by first expanding the store (`expand_store`) and then the account (`expand_account`).  
- The `inspect` step revealed that `store_expanded` was missing initially, but became available after `expand_store` was applied.  
- Publication succeeded only after `account_expanded` was completed, confirming it met the work order's target.  

**Supported Rule:**  
If the required output is `account_expanded`, expanding the store group (`expand_store`) is a necessary prerequisite in this case, as the account group was nested under the store group.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Whether `expand_account` could be applied directly without prior `expand_store` in other configurations (e.g., if the account group is not nested).  
- **Ruled Out:** The trajectory confirms that skipping `expand_store` would leave `account_expanded` unachievable here, as the account group was inaccessible until the store was expanded.  

**Alternative Explanations Preserved:**  
- The nesting hierarchy (store → account) may be specific to this worksheet. Other instances might require different expansion orders or no expansion at all if the account group is already exposed.  

**Applicability:**  
This rule applies to this instance but cannot be generalized without further evidence. Future tasks should verify nesting structure before assuming expansion dependencies.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Period Expansion Dependency

**Observed Rule**:  
To materialize the period key on records (achieve `period_expanded`), the `expand_period` tool must be applied **after** expanding store and account groups. This sequence ensures prerequisite outputs (`source_rows`) are available for publication.  

**Applicability**:  
- **Established**: In this instance, `expand_store` → `expand_account` → `expand_period` was required to unlock `source_rows` and meet the deliverable.  
- **Untested Possibilities**: Alternative sequences (e.g., expanding period first) or bypassing expansions via other tools (e.g., `map_lines`) are not ruled out.  
- **Ruled Out**: The evidence confirms that **without `expand_period`**, the required output `period_expanded` would not be achieved.  

**Unresolved Cases**:  
- Whether `expand_period` alone could suffice if `source_rows` were already present.  
- If other tools (e.g., `map_lines`) could indirectly enable period key materialization.  

**Trajectory Support**:  
- **R03**: `expand_store`, `expand_account`, and `expand_period` were sequentially applied, leading to `period_expanded` and successful publication.  

**Note**: This rule applies to this instance but cannot be generalized as an "always" rule without further testing.
</trajectory_skill>

<trajectory_skill id="R04">


### Skill: Dictionary Attachment Workflow

**Supported Rule**:  
When the required deliverable is to attach an account dictionary (`dictionary_attached`), use the `load_dictionary` tool immediately after inspection to fulfill the output. This is confirmed by trajectory **R04**, where `load_dictionary` successfully added `dictionary_attached` to available outputs, enabling publication.

**Applicability**:  
- **Prerequisite**: The worksheet must lack `dictionary_attached` in starting_stock (as in R04).  
- **Action**: Call `load_dictionary` without prior expansions or mappings, as these steps were unnecessary here.  
- **Validation**: Confirm `dictionary_attached` appears in available_outputs post-execution before publishing.

**Unresolved Cases**:  
- **Untested Possibility**: If the dictionary requires prior expansions (e.g., `expand_account`), but R04 shows this is not required here.  
- **Evidence-Ruled-Out**: Tools like `map_lines` or `aggregate` are irrelevant for dictionary attachment tasks, as their outputs (`mapped_rows`, `store_totals`) were not needed in R04.  

**Trajectory Reference**:  
- **R04**: `load_dictionary` (Step 2) completed `dictionary_attached`, enabling successful publication (Step 4).
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Map Lines for Reporting-Line Detail

**Supported Rule**:  
When the required output is `mapped_rows` (assigning reporting lines to source accounts), the necessary steps are:  
1. **Load the account dictionary** (if not already attached) to enable accurate mapping.  
2. **Expand the period group** (if not already expanded) to ensure temporal context is available.  
3. **Apply `map_lines`** to assign reporting lines to original postings.  

**Applicability**:  
This rule applies when the work order targets "reporting-line detail" and the starting stock includes `source_rows` (as in trajectory R05). The `map_lines` tool is sufficient to meet the deliverable if prerequisites (dictionary, period expansion) are met.  

**Observations from R05**:  
- `load_dictionary` and `expand_period` were required to prepare for `map_lines`.  
- `map_lines` directly produced the required `mapped_rows`, enabling publication.  
- No need to expand accounts/stores or index accounts, as these were already in starting stock.  

**Unresolved Cases**:  
- **Untested possibility**: If `source_rows` were missing, expanding a store or account group might be necessary.  
- **Evidence rules out**: Aggregation (`aggregate`) or indexing (`index_accounts`) are unnecessary here, as the deliverable does not require store totals or supplier record linkage.  

**Alternative Explanations**:  
- If `dictionary_attached` or `period_expanded` were already present in starting stock, they could be skipped.  
- Other expansions (e.g., `expand_account`) might be required in cases where account-specific mappings are needed, but this was not the case here.  

**Trajectory ID**: R05 (successful, optimal).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting Line Assignment Workflow

**Supported Rules:**  
- To deliver `mapped_rows` (reporting-line detail), **index_accounts** must first link source accounts to supplier keys, **load_dictionary** must attach the account dictionary, and **map_lines** must assign reporting lines to source postings.  
- **Publish** only after `mapped_rows` is available and all prerequisites are satisfied.  

**Applicability:**  
- This sequence applies when the worksheet includes `source_rows` and requires mapping to reporting lines. The trajectory confirms that `index_accounts`, `load_dictionary`, and `map_lines` are necessary steps here.  

**Unresolved Cases:**  
- Whether `load_dictionary` is always required (e.g., if the dictionary is already attached via `starting_stock`).  
- Whether alternative paths (e.g., skipping expansions) could achieve the same result if `account_expanded`/`period_expanded`/`store_expanded` are not needed.  

**Evidence from Trajectory R06:**  
- Observations confirm that `index_accounts` (step 1), `load_dictionary` (step 2), and `map_lines` (step 3) were required to produce `mapped_rows`, which enabled successful publication (step 4).  
- The evidence **rules out** the need for `aggregate` or expansions (`expand_account`, etc.) in this case, as they were not used.  
- A single example (R06) cannot establish that these steps are universally required, but they are **sufficient for this task**.  

**Alternative Explanations:**  
- If `dictionary_attached` were already present in `starting_stock`, `load_dictionary` might be skipped.  
- If `account_index` were precomputed, `index_accounts` could be omitted. However, the trajectory shows these steps were needed here.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Dictionary-Indexed Aggregation Workflow

**Supported Rule**:  
When the starting_stock includes `account_expanded`, `period_expanded`, `store_expanded`, and `source_rows`, the required `store_totals` can be achieved via the sequence:  
`load_dictionary` → `map_lines` → `aggregate` → `publish`.  

**Applicability**:  
This sequence is valid when:  
- The account dictionary is missing (requires `load_dictionary`).  
- `mapped_rows` are needed to generate `store_totals` via aggregation.  
- No prior expansions (e.g., `expand_account`, `expand_period`) are required, as their outputs are already in starting_stock.  

**Observations from R07**:  
- `load_dictionary` attached the dictionary, enabling `map_lines` to assign reporting lines.  
- `map_lines` generated `mapped_rows`, which fed into `aggregate` to produce `store_totals`.  
- Publication succeeded after all required outputs were present.  

**Untested Possibilities**:  
- Whether `expand_account`/`expand_period` would be required if starting_stock lacked their outputs (not tested here).  
- Alternative orders (e.g., `index_accounts` before `map_lines`) are unexplored.  

**Evidence-Ruled-Out Cases**:  
- Redundant expansions (e.g., `expand_store`) are unnecessary when `store_expanded` is already in starting_stock.  
- Direct aggregation from `source_rows` without `map_lines` is invalid (requires `mapped_rows`).  

**Note**: This rule applies to this instance but may not generalize to cases where starting_stock lacks expanded groups or the dictionary.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expand All Three Groups to Reveal Source Rows

**Supported Rule**:  
Expanding the `store`, `account`, and `period` groups (via `expand_store`, `expand_account`, `expand_period`) is necessary to make `source_rows` available for publication. In trajectory **R08**, these three expansions were performed sequentially, followed by `publish`, which succeeded because `source_rows` became available after the final expansion of the period group. This suggests that all three expansions are required to unlock the deliverable data.

**Applicability**:  
This rule applies when the target deliverable requires `source_rows` and the initial worksheet lacks them. The expansions likely resolve nested groupings that obscure the source data. The order of expansions in this case (store → account → period) worked, but alternative orders (e.g., period first) may also be valid, as the evidence does not rule them out.

**Unresolved Cases**:  
- **Untested Possibility**: Could fewer than three expansions suffice? (e.g., skipping `expand_account` if the dictionary is already attached).  
- **Evidence-Ruled-Out Case**: Publishing without all three expansions fails, as `source_rows` are not available until the period group is expanded.  

**Observations from R08**:  
- After `expand_store`, `account_expanded` and `store_expanded` were available but not `source_rows`.  
- After `expand_period`, `source_rows` appeared in `available_outputs`, enabling successful publication.  
- No calls to `map_lines` or `aggregate` were needed, as the deliverable did not require transformed or aggregated data.  

**Alternative Explanations**:  
- The `account_index` and `dictionary_attached` in `starting_stock` might have pre-enabled partial expansions, but the trajectory still required all three expansions to unlock `source_rows`.  
- The period expansion may have triggered a cascading reveal of source data tied to time-bound records.  

This skill emphasizes prioritizing group expansions to unlock raw data, reserving mapping/aggregation for deliverables requiring transformed outputs.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: **Expand Period to Enable Indexing**

**Supported Rule:**  
To generate the `account_index`, first expand the period group to obtain `source_rows`, as this is a prerequisite for `index_accounts`. This step is critical when `source_rows` are not present in the initial worksheet.

**Applicability:**  
- **Observed Case (Trajectory R09):**  
  The `source_rows` were missing initially. Expanding the period group (`expand_period`) added `source_rows`, enabling the `index_accounts` operation to produce the required `account_index`. This sequence was necessary for publication.  

- **Untested Possibility:**  
  If `source_rows` were already available in the worksheet (e.g., via a different expansion or supplier input), `expand_period` might be skipped. However, this trajectory confirms that `expand_period` is required when `source_rows` are absent.  

**Evidence Rules Out:**  
- Direct use of `index_accounts` without first obtaining `source_rows` via `expand_period` (as attempted in this case, but only after `expand_period` was executed).  

**Unresolved Cases:**  
- Whether other expansions (e.g., `expand_account` or `expand_store`) could indirectly provide `source_rows` in different contexts. This trajectory does not test such alternatives.  

**Action Plan:**  
1. Inspect the worksheet to confirm presence of `source_rows`.  
2. If missing, call `expand_period` to unlock `source_rows`.  
3. Apply `index_accounts` to generate `account_index`.  
4. Publish once the required output is present.  

**Note:** A single trajectory cannot confirm universal dependencies, but this pattern holds for cases where `source_rows` are not preloaded.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Mapping Requires Preceding Expansions and Dictionary Attachment

**Supported Rule**:  
To produce `mapped_rows` (the required output for "Reporting-line detail"), the sequence `expand_account → load_dictionary → expand_period → map_lines` is necessary. This ensures prerequisites like `account_expanded`, `dictionary_attached`, and `period_expanded` are available before mapping.  

**Applicability**:  
- **Observations**: In trajectory R10, these steps were executed in order, and `mapped_rows` became available after `map_lines` (step 4). Publication succeeded only after this chain completed.  
- **Dependencies**: `map_lines` requires `source_rows` (untested here but implied by initial missing outputs) and prerequisites like `account_index` (already in starting_stock).  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Whether `expand_store` or `aggregate` could be omitted in similar cases (trajectory R10 did not require `store_totals` or `store_expanded` beyond starting_stock).  
- **Ruled Out**: Aggregation (`aggregate`) is unnecessary here, as the deliverable does not require `store_totals`. Also, reusing `store_expanded` from starting_stock avoids redundant expansion.  

**Alternative Explanations**:  
- If `source_rows` were missing, `expand_period` might fail (untested).  
- The order of `expand_account` and `expand_period` might be flexible if dependencies are met (untested).  

**Cited Evidence**: Trajectory R10 (steps 1–5), where `mapped_rows` was achieved only after preceding expansions and dictionary attachment.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Account Expansion Prerequisites

**Supported Rule:**  
Expanding an account group (`expand_account`) requires the presence of `source_rows` on the worksheet. In this case, the attempt to call `expand_account` after `index_accounts` and `load_dictionary` failed, indicating that `source_rows` (or a prerequisite for them) were missing. This suggests that `map_lines` (which produces `mapped_rows` and replaces `source_rows`) may be a required prerequisite for `expand_account`.

**Applicability:**  
- **Established by Observations:**  
  - The trajectory shows `expand_account` resulted in a `candidate_void` after `index_accounts` and `load_dictionary`, implying a missing prerequisite.  
  - `source_rows` were initially missing from `available_outputs`, and `map_lines` (which generates `mapped_rows`) was never called.  

- **Untested Possibility:**  
  - `source_rows` might already be present in the base worksheet without requiring `map_lines` (e.g., if the base worksheet contains raw data). This case is not ruled out by the evidence.  

- **Evidence-Ruled-Out Possibility:**  
  - `expand_account` can succeed without ensuring `source_rows` are available (or their equivalent). The failure here directly contradicts this.  

**Unresolved Cases:**  
- Whether `source_rows` are inherently present in the base worksheet or always require `map_lines` to generate them.  
- If alternative tools (e.g., `aggregate` or `expand_store`) could indirectly enable `expand_account` by modifying the worksheet state.  

**Trajectory Reference:**  
- **ID:** R11  
- **Key Observation:** `expand_account` failed after `index_accounts` and `load_dictionary`, with `source_rows` missing from `available_outputs`.  

**Actionable Insight:**  
To safely call `expand_account`, verify that `source_rows` are available (via `map_lines` if necessary) and that no prior operations have voided the candidate. This example does not confirm a universal rule but highlights a critical dependency in this context.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Dependency

**Supported Rule:**  
To attach the account dictionary (`dictionary_attached`), the `index_accounts` operation must be completed first to establish the mapping between source accounts and supplier records. This ensures the dictionary has valid reference keys before attachment.

**Applicability:**  
- **Required Prerequisite:** `index_accounts` → `load_dictionary`  
- **Observed in Trajectory R12:** The attempt to call `load_dictionary` failed with a `candidate_void` after expanding account and period groups but before indexing accounts. This suggests the absence of `account_index` (produced by `index_accounts`) invalidated the dictionary attachment.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `load_dictionary` succeed if `index_accounts` is called *after* `load_dictionary`? (Not ruled out by this evidence.)  
- **Evidence-Ruled Out:** Using `load_dictionary` without first completing `index_accounts` is invalid in this context.  

**Alternative Explanations Preserved:**  
The failure might also depend on other untested factors (e.g., missing `source_rows` or incomplete group expansions). However, the trajectory confirms that `index_accounts` is a critical predecessor for `load_dictionary` in this task configuration.  

**Cited Trajectory:** R12 (steps 1–4; terminal failure on `load_dictionary`).
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: **Period Expansion Dependency Check**

**Observations Established:**  
- Expanding the period group (`expand_period`) resulted in an irreversible void when attempted after expanding the store group (`expand_store`). This suggests that `expand_period` may require unmet prerequisites or a different operational sequence.  
- The `expand_store` action was successful, indicating that store expansion is valid in this context, but period expansion is not yet feasible under the same conditions.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Directly expanding the period group without additional prerequisites (e.g., mapping lines, indexing accounts, or attaching a dictionary) is invalid here. The void indicates this path is blocked.  
- **Untested:** Alternative sequences (e.g., expanding account groups first, attaching a dictionary, or mapping lines before period expansion) might resolve the dependency issue. These remain untested in this trajectory.  

**Applicability & Limitations:**  
- This rule applies to scenarios where `expand_period` fails after `expand_store` but does not generalize to other workflows (e.g., period expansion after account indexing).  
- A single example cannot confirm whether other sequences (e.g., `expand_account` → `expand_period`) would succeed.  

**Cited Trajectory:**  
- **R13**: `expand_period` voided the candidate after `expand_store`, with no prior mapping or dictionary attachment.  

**Alternative Explanations:**  
- The period group may require a different expansion order (e.g., period before store) or additional steps like `map_lines` or `load_dictionary` to unlock access.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Index Accounts After Expanding Account Group

**Supported Rule**:  
The evidence establishes that applying `index_accounts` without first expanding the account group (`expand_account`) results in an irreversible failure (candidate void). This is confirmed by the trajectory where `index_accounts` was called at step 4, leading to `candidate_voided: true` and termination of the order.

**Applicability**:  
- **Required Prerequisite**: `expand_account` must be executed before `index_accounts`.  
- **Observation**: In trajectory R14, `index_accounts` failed because `account_expanded` was not in `available_outputs` (it was missing initially and never produced).  

**Untested Possibilities**:  
- Whether `expand_account` followed by `index_accounts` would succeed (not tested in this trajectory).  
- Whether other steps (e.g., `map_lines` or `load_dictionary`) are required for the deliverable `source_rows` (not addressed here).  

**Alternative Explanations**:  
- The failure might also stem from missing prerequisites for `index_accounts` beyond `account_expanded` (e.g., incomplete data mapping or dictionary attachment).  
- The `source_rows` deliverable might require `map_lines` to assign reporting lines, but this was not attempted in the trajectory.  

**Cited Evidence**:  
- Trajectory R14: `index_accounts` caused `candidate_voided: true` when `account_expanded` was not available.  
- Initial `available_outputs` included `account_index` but not `account_expanded`, indicating the expansion step was unperformed.  

**Actionable Guidance**:  
Always perform `expand_account` before `index_accounts` to avoid voiding the candidate. Prioritize expansions (`expand_store`, `expand_period`, `expand_account`) to unlock prerequisites for indexing and mapping.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Mapping Prerequisites

**Supported Rule:**  
The `map_lines` operation requires the presence of `source_rows` in the available outputs. If `source_rows` are missing, applying `map_lines` will void the candidate and end the order.  

**Applicability:**  
In trajectory **R15**, the attempt to call `map_lines` failed because `source_rows` were not present in the available outputs (observed in step 4). The available outputs at that point included `account_expanded`, `account_index`, `base_worksheet`, `dictionary_attached`, and `store_expanded`, but not `source_rows`. This directly triggered the irreversible failure.  

**Untested Possibility vs. Evidence-Ruled-Out Case:**  
- **Untested:** Whether expanding a group (e.g., `expand_period`) or another tool could generate `source_rows` was not explored in this trajectory.  
- **Ruled Out:** The use of `map_lines` without `source_rows` is explicitly invalid, as confirmed by the terminal outcome where the operation voided the candidate.  

**Unresolved Cases:**  
The trajectory does not clarify if `source_rows` could be generated via an expansion step (e.g., `expand_account`, `expand_store`, or `expand_period`) or if they are a prerequisite input. This requires further testing.  

**Observation Cited:**  
Step 4 of R15: `map_lines` failed due to missing `source_rows`, as evidenced by the `candidate_void` status and the absence of `source_rows` in the available outputs.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Account Dictionary Attachment for Mapping Lines

**Supported Rules and Observations:**
- **Necessity of Dictionary Attachment:** The trajectory shows that attempting `map_lines` without prior `load_dictionary` resulted in a voided candidate (step 4). This suggests that attaching the account dictionary (`dictionary_attached`) is a prerequisite for mapping lines, as the operation failed despite having `account_index` and `source_rows` available. The evidence **rules out** the possibility of successfully executing `map_lines` without first attaching the dictionary.
- **Order of Operations:** Expanding the period (`expand_period`) and indexing accounts (`index_accounts`) were successfully executed before the failure. These steps are **not ruled out** as prerequisites for mapping lines, but their sufficiency is untested without dictionary attachment.

**Untested Possibilities:**
- Whether alternative methods (e.g., reordering steps, using different outputs) could bypass the need for `load_dictionary` is **untested**. The failure here does not definitively prove that dictionary attachment is the *only* way to enable `map_lines`.

**Applicability:**
- This rule applies to work orders requiring `mapped_rows` and `store_totals`, where `map_lines` is part of the processing chain. It highlights the interdependence of `load_dictionary` and `map_lines`.

**Unresolved Cases:**
- The trajectory does not confirm whether `load_dictionary` is universally required for `map_lines` or if its necessity depends on other factors (e.g., worksheet configuration). Further testing is needed to validate this dependency. 

**Cited Trajectory:**  
- **R16** (steps 2–4): `expand_period` → `index_accounts` → `map_lines` failed due to missing `dictionary_attached`.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Mapping Precedence for Aggregation

**Supported Rule**:  
To deliver reporting-line detail (targeting `mapped_rows`), **`map_lines` must be executed before any aggregation**. The trajectory confirms this: attempting `aggregate` without prior `map_lines` (which produces `mapped_rows`) caused irreversible failure (step 4). This aligns with the tool dependency chain:  
- `map_lines` → `mapped_rows` (required input for `aggregate`).  

**Applicability**:  
- If `mapped_rows` is missing, `aggregate` cannot proceed.  
- The trajectory’s failure stemmed from applying `aggregate` prematurely, violating the prerequisite dependency.  

**Unresolved Cases**:  
- Alternative paths (e.g., reordering operations, using `inspect` to confirm prerequisites) were not tested.  
- The necessity of `load_dictionary` (step 2) for `map_lines` remains unverified, as the trajectory did not attempt `map_lines` after loading the dictionary.  

**Observations from R17**:  
- `aggregate` failed because `mapped_rows` was absent (terminal state: `candidate_voided: true`).  
- `map_lines` was never invoked, despite being the only tool producing `mapped_rows`.  
- `load_dictionary` succeeded but did not directly contribute to the failed outcome.  

**Key Takeaway**:  
Aggregation depends on prior mapping. Future tasks must verify `mapped_rows` existence before invoking `aggregate`.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Period Expansion Requirement

**Supported Rule:**  
If the work order requires `period_expanded` as a deliverable (e.g., for "period key materialization"), the `expand_period` tool **must be applied** before publication. This step is **not optional** and **cannot be inferred** from other expansions (e.g., `expand_store` or `expand_account`).

**Applicability:**  
- When the target explicitly mentions materializing period keys (e.g., "Period handoff").  
- When `period_expanded` is listed as a `required_output` but is missing from `available_outputs` during inspection.  

**Observations from Trajectory R18:**  
- The agent expanded `store` and `account` but **omitted** `expand_period`, leaving `period_expanded` unproduced.  
- The failed publication confirmed that `period_expanded` was **not available** in `available_outputs` at the time of submission.  
- The evidence **rules out** the possibility that `expand_store` or `expand_account` alone would satisfy the deliverable.  

**Untested Possibility:**  
- Whether `expand_period` would succeed if applied **before** `expand_store` or `expand_account` (reordering might affect group expansion dependencies).  

**Alternative Explanations Preserved:**  
- The agent might have misinterpreted the "period key materialization" target as requiring only `store_expanded` or `account_expanded`.  
- The `expand_period` tool might have been deemed unnecessary if the worksheet already contained implicit period data (though this is not supported by the evidence).  

**Actionable Insight:**  
Always inspect `available_outputs` to confirm `period_expanded` is present **before** publishing. If missing, apply `expand_period` explicitly, even if other expansions are completed.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment Requirement

**Observations:**
- Trajectory **R19** failed publication because the required output `dictionary_attached` was never produced.
- The `load_dictionary` tool, which produces `dictionary_attached`, was not called during the episode.
- Inspection steps confirmed the absence of `dictionary_attached` in available outputs until termination.

**Supported Rule:**
- To satisfy a work order targeting `dictionary_attached`, the `load_dictionary` tool **must** be applied. This is the only way to generate the required output.

**Applicability:**
- This rule applies when the target deliverable explicitly requires `dictionary_attached` and the starting_stock does not already include it.

**Unresolved Cases:**
- The trajectory does not test whether `load_dictionary` requires prerequisites (e.g., prior expansions or mappings). Alternative explanations (e.g., needing `account_expanded` first) remain possible but unverified.

**Key Evidence:**
- In R19, the final publication attempt failed despite completing `expand_period` and inspecting the worksheet. The missing `dictionary_attached` directly caused the rejection.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Identify Minimal Steps to Unlock Required Output**

**Supported Rules:**
- **Expand period groups** (via `expand_period`) is necessary to unlock `source_rows` when it is listed as initially missing but becomes available after this step.  
- **Load_dictionary** is required before any mapping operations to attach the account dictionary to the workbook.  
- **Avoid unnecessary processing**: Mapping (`map_lines`) and aggregation (`aggregate`) are not required if the deliverable is `source_rows` (as confirmed by the initial work order target). These steps replace `source_rows` with `mapped_rows` and `store_totals`, which may invalidate the deliverable.  

**Applicability:**  
- This applies when the target deliverable is `source_rows` and no further transformation (e.g., mapping or aggregation) is specified.  
- Observed in trajectory **R20**: `source_rows` became available after `expand_period` but was overwritten by `map_lines`, leading to a failed publication.  

**Unresolved Cases:**  
- Whether `source_rows` alone satisfies the deliverable without additional processing (e.g., if `source_rows` inherently includes period, store, account, and amount).  
- If the supplier’s batch already contains `source_rows` (as per `starting_stock`), why it was initially missing and required expansion.  

**Citations:**  
- Trajectory **R20** shows `source_rows` appears in `available_outputs` after `expand_period` (step 3), but subsequent `map_lines` (step 4) replaced it, causing the publication to fail.  
- The work order explicitly requests `source_rows` as the deliverable, not `mapped_rows` or `store_totals`.  

**Alternative Explanations:**  
- The `source_rows` might require implicit dependencies (e.g., dictionary attachment or account expansion) to be fully populated, even if it appears in `available_outputs`.  
- The publication failure might stem from missing metadata (e.g., `period_expanded` or `account_expanded`) rather than the presence of `source_rows`.
</trajectory_skill>