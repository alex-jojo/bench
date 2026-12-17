<trajectory_skill id="R01">


### Provisional Skill: Store Expansion for Direct Output Delivery  
**Supported Rule**: If the required output is `store_expanded` and the worksheet already contains `base_worksheet`, then performing `expand_store` followed by `publish` suffices to meet the deliverable.  
**Applicability**: Valid when the target explicitly requires `store_expanded` and no other grouping expansions (e.g., `account_expanded`, `period_expanded`) are needed.  
**Unresolved Cases**:  
- **Untested Possibility**: Could `store_expanded` be achieved via a chain involving `map_lines` or `aggregate` in other contexts?  
- **Evidence Rules Out**: This trajectory demonstrates that `expand_store` alone produces `store_expanded` without requiring intermediate steps like `index_accounts` or `load_dictionary`.  
**Observations**:  
- Trajectory R01 confirms `expand_store` directly generates `store_expanded` (step 2).  
- Publication succeeds immediately after (step 4), indicating no further processing was needed.  
**Note**: This rule is instance-specific; other work orders may require additional steps (e.g., `map_lines` for reporting lines).
</trajectory_skill>

<trajectory_skill id="R02">


### Skill: Expand Period for Period Key Materialization  
**Supported Rule**:  
If the target requires `period_expanded` as the deliverable, perform `expand_period` to generate it, then `publish` to finalize. This sequence is validated by trajectory **R02**, where expanding `period` directly produced the required output and enabled successful publication.  

**Observations**:  
- **Confirmed**: `expand_period` (step 3) created `period_expanded`, which satisfied the work order’s requirement.  
- **Untested Possibility**: Expanding other groups (e.g., `store`, `account`) may be unnecessary here, but the trajectory included `expand_store` (step 2) without adverse effects. This does not invalidate the rule but highlights potential redundancy.  
- **Evidence Rules Out**: No need to expand `account` or `store` if `period_expanded` is the sole required output.  

**Applicability**:  
Use this rule when the deliverable explicitly requires `period_expanded` and no other grouping expansions are mandated.  

**Unresolved Cases**:  
- If multiple grouping expansions (e.g., `period` and `store`) are required, this rule does not address their order or necessity.  
- The rule assumes `period_expanded` is the only required output; additional steps may be needed for other deliverables.  

**Citation**: Trajectory **R02** (step 3) demonstrates that `expand_period` directly produces the required output, leading to publication success.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: **Account Expansion for Required Output**

**Supported Rule**:  
If the required output is `account_expanded`, then the operation `expand_account` must be performed directly, as it is the sole tool that produces this output. This is confirmed by the trajectory (R03), where `expand_account` (Step 3) generates `account_expanded` in the available outputs, enabling successful publication.  

**Applicability**:  
This rule applies when the target deliverable explicitly requires `account_expanded` and no other outputs (e.g., `mapped_rows`, `store_totals`) are needed. It assumes the base worksheet and prerequisites (e.g., `source_rows`) are already present.  

**Unresolved Cases**:  
- **Alternative Path**: Could `account_expanded` be derived indirectly (e.g., via `map_lines` or `index_accounts`)? The trajectory does not test this, so it remains untested.  
- **Prerequisite Dependencies**: The trajectory skips steps like `load_dictionary` or `map_lines`, but their absence does not invalidate the rule here, as the required output is achieved independently.  

**Observations**:  
- **Ruled Out**: Steps like `expand_store` or `expand_period` are not required for `account_expanded`, as the trajectory succeeds without them.  
- **Confirmed**: `expand_account` is critical, as its absence (e.g., skipping Step 3) would leave `account_expanded` missing, preventing publication.  

**Caveat**:  
This rule is specific to the scenario where `account_expanded` is the sole required output. Other workflows requiring additional steps (e.g., aggregation or mapping) may differ.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Direct Account Index Generation  
**Supported Rule**: If the `dictionary_attached` and `base_worksheet` are already available, the `index_accounts` tool can be applied directly to produce `account_index` without requiring intermediate expansions (e.g., `expand_account`, `expand_period`, `expand_store`) or mappings (`map_lines`).  

**Applicability**:  
- **Valid in this case**: The trajectory confirms that `index_accounts` succeeded immediately after `inspect`, bypassing expansions and mappings. The `dictionary_attached` (supplied in `starting_stock`) and `base_worksheet` (preloaded) provided the necessary prerequisites.  
- **Untested possibility**: If `dictionary_attached` were missing, `load_dictionary` would be required first. However, this scenario is not ruled out here, as the current evidence only validates the case where the dictionary is already present.  

**Evidence Rules Out**:  
- Expansions (e.g., `expand_account`) are unnecessary when the `index_accounts` tool can directly process the preloaded `base_worksheet` and `dictionary_attached`.  
- Mappings (`map_lines`) are not required here, as the target output (`account_index`) does not depend on source rows or reporting lines.  

**Unresolved Cases**:  
- If the `base_worksheet` or `dictionary_attached` were absent, additional steps (e.g., `load_dictionary`, `expand_account`) might be needed. This remains untested in the provided trajectory.  
- The skill does not address cases where multiple grouping keys (e.g., store, period) require aggregation (`aggregate`) after indexing.  

**Citation**: Trajectory `R04` demonstrates the validity of this rule, with `index_accounts` producing the required `account_index` in 2 calls (steps 2–4), avoiding unnecessary expansions or mappings.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Mapped Rows Generation via Indexing and Expansion

**Supported Rules:**  
1. **Prerequisite Order:** To produce `mapped_rows`, first execute `index_accounts` to build the account index, then `expand_account` to open the account group. This sequence ensures the necessary data linkage and structure for mapping.  
2. **Final Publication:** Once `mapped_rows` is generated, use `publish` to submit the worksheet, as it meets the deliverable requirement.  

**Applicability:**  
- Valid when `account_expanded` is initially missing (as in this trajectory) and `dictionary_attached` is already available.  
- Requires `source_rows` to be present for mapping (implied by the tool's dependency).  

**Unresolved Cases:**  
- **Alternative Paths:** If `account_expanded` were already available, `expand_account` might be skipped. However, this trajectory rules out skipping it due to its absence in `starting_stock`.  
- **Other Expansions:** The success here does not confirm whether `expand_period` or `expand_store` are always required, as they were pre-supplied in this case.  

**Citation:**  
Trajectory `R05` demonstrates that the sequence `index_accounts → expand_account → map_lines → publish` achieves the target output under the given conditions. The evidence excludes alternative paths that omit `expand_account` when it is initially missing.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting-line Assignment Workflow  
**Rule:** To deliver `mapped_rows` for reporting-line detail, **load the dictionary** (`load_dictionary`) first to attach the account dictionary, then **index accounts** (`index_accounts`) to link source accounts to supplier keys, followed by **mapping lines** (`map_lines`) to assign reporting lines. Finally, **publish** the worksheet once `mapped_rows` is generated.  

**Applicability:** This sequence is required **if the dictionary is not already attached** (as in the trajectory `R06`, where `dictionary_attached` was initially missing). It assumes the starting stock includes `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  

**Untested Possibility:** If the dictionary is already attached (e.g., via prior steps or supplier data), `load_dictionary` may be skipped. However, this trajectory rules out skipping `index_accounts` or `map_lines` in this context.  

**Alternative Explanations:**  
- If `account_index` or `mapped_rows` are already present, steps may be reordered or omitted.  
- The order of `expand_account`, `expand_period`, and `expand_store` might vary without affecting the final output, as they are independent legal operations.  

**Citation:** Trajectory `R06` demonstrates success with this sequence, achieving the target in 4 calls. The terminal outcome confirms `mapped_rows` was valid and accepted for publication.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Sequential Processing for Store Totals**  
**Supported Rule**: To deliver `store_totals`, first execute `index_accounts` to create `account_index`, then `map_lines` to generate `mapped_rows`, followed by `aggregate` to produce `store_totals`. Finalize with `publish` once all required outputs are present.  

**Applicability**:  
- **Established by Trajectory R07**: The sequence `index_accounts → map_lines → aggregate → publish` successfully generated the required deliverable (`store_totals`) without voiding the candidate.  
- **Prerequisite Dependency**: `aggregate` requires both `account_index` (from `index_accounts`) and `mapped_rows` (from `map_lines`) to function.  

**Unresolved Cases**:  
- **Alternative Order**: Could `expand_account`/`expand_period`/`expand_store` be used before `index_accounts`? Trajectory R07 did not test this, but the initial `starting_stock` already included expanded groups, so their omission may not invalidate the rule.  
- **Skipped Steps**: What if `inspect` is used to verify outputs mid-process? Trajectory R07 skipped it, but the success suggests it’s optional if outputs are already confirmed.  

**Excluded Possibility**:  
- **Direct Aggregation**: Attempting `aggregate` before `index_accounts` or `map_lines` would fail (as seen in the public instructions: missing prerequisites void the candidate).  

**Note**: This rule applies to the specific conditions of Trajectory R07. Other workflows may require additional steps (e.g., expansions) depending on initial state.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Group Expansion Prerequisites for Source Rows

**Supported Rule:**  
Expanding the outermost groups (`expand_store`, `expand_period`, `expand_account`) in sequence is necessary to unlock the `source_rows` output, enabling publication. This sequence ensures the required outputs (`account_expanded`, `period_expanded`, `store_expanded`, `source_rows`) are available for the deliverable.

**Applicability:**  
Valid when the work order requires `source_rows` as the deliverable and the starting_stock does not include it. The sequence of expansions unlocks intermediate outputs that implicitly support the final deliverable.

**Unresolved Cases:**  
- **Untested Possibility:** Whether `map_lines` or `aggregate` could replace some expansions in other contexts (e.g., if `source_rows` is derived from mapped data).  
- **Evidence Rules Out:** Direct use of `map_lines` or `aggregate` in this trajectory, as they were not called despite being available tools.  

**Citation:**  
Trajectory `R08` (synthetic) demonstrates success via `expand_store → expand_period → expand_account → publish`, with `source_rows` appearing in available_outputs after `expand_account`. This path is optimal (4 calls) and aligns with the terminal success.  

**Note:** This rule is instance-specific; other workflows may require additional steps like `map_lines` or `load_dictionary`, but this trajectory does not test those scenarios.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: **Direct Dictionary Attachment for Batch Handoff**

**Supported Rule**:  
If the required output is `dictionary_attached` and the worksheet already contains the supplier's batch (`base_worksheet`), then **loading the dictionary** (`load_dictionary`) is sufficient to fulfill the deliverable, followed by **publication** (`publish`). This avoids unnecessary expansions (e.g., `expand_account`, `expand_period`, `expand_store`) or mappings (e.g., `map_lines`, `index_accounts`) when the dictionary is already attached.

**Applicability**:  
This rule applies to work orders where:  
1. The target explicitly requires `dictionary_attached` as the sole deliverable.  
2. The `base_worksheet` and `starting_stock` include the supplier's batch.  
3. No grouping or mapping operations (e.g., `aggregate`, `map_lines`) are needed for the deliverable.  

**Unresolved Cases**:  
- **Untested Possibility**: If the dictionary requires additional validation (e.g., linking to account indices), further steps like `index_accounts` might be necessary.  
- **Ruled Out**: Expansions (e.g., `expand_account`) are unnecessary here, as the trajectory succeeded without them.  

**Observations**:  
- Trajectory `R09` achieved success by directly loading the dictionary and publishing, bypassing other tools.  
- The `load_dictionary` step alone completed the required output (`dictionary_attached`), confirming its sufficiency for this case.  

**Caveat**:  
This rule is provisional and derived from a single instance. It does not generalize to cases requiring aggregation, mapping, or expanded groups. Always verify prerequisites (e.g., `source_rows`, `account_index`) if additional steps are needed.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Mapped Rows  
**Supported Rule**: To produce `mapped_rows` for a reporting-line detail task, the sequence of operations `expand_period`, `index_accounts`, `expand_account`, `map_lines`, and `publish` must be executed in that order. This sequence ensures all prerequisites (e.g., `period_expanded`, `account_index`, `account_expanded`) are available for `map_lines` to assign reporting lines.  

**Observations**:  
- The trajectory successfully achieved the target output (`mapped_rows`) by following this order, validated by the terminal success (`task_success`: `true`, `correct_submission`: `true`).  
- Intermediate steps (e.g., `expand_period` unlocking `source_rows`, `index_accounts` creating `account_index`) align with tool dependencies described in the public interface.  

**Untested Possibility**: Alternative sequences (e.g., `expand_account` before `expand_period`) might also work, but this trajectory does not test or rule out such variations.  

**Unresolved Case**: The synthetic nature of the trajectory (marked `synthetic`: `true`) means this rule applies to the specific instance but cannot be generalized as an "always" rule. Other configurations may require different steps.  

**Citation**: Trajectory `R10` (steps 1–5) demonstrates this sequence as effective under the given conditions.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Group Expansion Prerequisites  
**Rule:** Expanding a group (e.g., `period_expanded`) requires prior completion of prerequisite operations such as `load_dictionary`, `index_accounts`, and potentially other group expansions (e.g., `account_expanded` or `store_expanded`).  
**Applicability:** This rule applies when the target group expansion fails due to missing prerequisites, as observed in trajectory R11.  
**Unresolved Cases:** The exact dependency order (e.g., whether `account_expanded` or `store_expanded` must precede `period_expanded`) remains untested. Trajectory R11’s failure to expand `period_expanded` at step 4 rules out standalone expansion without prior steps like `load_dictionary` and `index_accounts`, but does not confirm the necessity of other expansions.  
**Observations:**  
- **Ruled Out:** Attempting `expand_period` without `load_dictionary` (step 2) or `index_accounts` (step 3) results in a failed candidate void.  
- **Untested:** Whether `account_expanded` or `store_expanded` must be completed before `period_expanded` remains unresolved.  
**Citation:** Trajectory R11 (step 4) demonstrates that premature expansion of `period_expanded` leads to irreversible failure, establishing the need for prerequisite operations.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Prerequisite Dependency for Account Indexing

**Supported Rule**:  
To successfully generate the `account_index`, the `load_dictionary` tool must be executed **before** the `index_accounts` tool. This ensures the account dictionary is attached, which is a prerequisite for mapping source accounts to supplier record keys.

**Applicability**:  
This rule applies when the deliverable requires the `account_index` and the `dictionary_attached` output is explicitly needed for the indexing process. It is inferred from the failure in trajectory R12, where `index_accounts` was called without prior `load_dictionary`, leading to a candidate void.

**Unresolved Cases**:  
- **Alternative Prerequisite**: The failure might also stem from missing `source_rows` (not explicitly tied to a tool in the provided context). However, the trajectory's `available_outputs` after `expand_account` included `source_rows`, suggesting it was implicitly available, making `dictionary_attached` the more critical missing prerequisite.  
- **Tool Order Flexibility**: The rule assumes tool order is critical, but the public interface allows reordering "independent legal operations." This creates ambiguity about whether `load_dictionary` is always required before `index_accounts` or if exceptions exist in other configurations.

**Citation**:  
Trajectory R12 demonstrates that omitting `load_dictionary` before `index_accounts` results in a failure, ruling out the possibility of completing the task without it in this context. A single example cannot confirm this as an absolute rule, but it highlights the necessity of `dictionary_attached` in this instance.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Account Expansion Prerequisite  
**Rule:** To successfully expand an account group (`expand_account`), the `account_index` must be generated prior to the expansion step.  
**Applicability:** This rule applies when the target output is `account_expanded`, and the worksheet lacks the `account_index` prerequisite.  
**Observations:**  
- In trajectory **R13**, the attempt to call `expand_account` resulted in a **candidate void** (step 4), despite the `dictionary_attached` output being available. This suggests the absence of the `account_index` (required for mapping accounts) caused the failure.  
- The `index_accounts` tool was not executed in this trajectory, leaving the `account_index` unproduced.  
**Unresolved Cases:**  
- If `account_index` is already present, `expand_account` may succeed.  
- The failure could also stem from other untested dependencies (e.g., unexpanded period/store groups).  
**Alternative Explanations:**  
- The `dictionary_attached` might not suffice without additional configuration.  
- The `expand_account` tool could require a specific order relative to `expand_store` or `map_lines`.  
**Caveat:** This rule is **not universal**; it is inferred from a single failed attempt and may not apply to all configurations.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: **Avoid Redundant Dictionary Loading**  
**Supported Rule**: If `dictionary_attached` is already present in `available_outputs`, attempting to call `load_dictionary` again will cause an irreversible failure, voiding the candidate and ending the order.  
**Applicability**: This rule applies when the workflow requires attaching an account dictionary, and the `dictionary_attached` output is already available from starting stock or prior operations.  
**Unresolved Case**: The trajectory does not test whether reloading the dictionary under different conditions (e.g., with modified parameters) might succeed.  
**Observations**:  
- Trajectory R14 fails at Step 4 when `load_dictionary` is called after `dictionary_attached` is already in `available_outputs` (from starting stock). The system voids the candidate, ending the order.  
- This rules out reusing `load_dictionary` for the same dictionary once it is attached.  
- Alternative explanations (e.g., the dictionary needing reattachment for a different purpose) are untested and not supported by this case.  
**Citation**: Trajectory ID `R14` (step 4), terminal feedback `candidate_void` with `irreversible_failure: true`.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Map Lines Prerequisite  
**Rule:** `map_lines` requires `source_rows` as a prerequisite. If `source_rows` are not available, invoking `map_lines` results in a candidate void.  
**Applicability:** This rule applies when `map_lines` is attempted without confirming `source_rows` are present in `available_outputs`.  
**Observations:**  
- Trajectory **R15** shows `map_lines` failed due to missing `source_rows` (not listed in `available_outputs` after `index_accounts`).  
- The terminal outcome confirms the failure, with `task_success`: `false` and `scrapped`: `true`.  
**Unresolved Cases:**  
- If `source_rows` are implicitly part of `base_worksheet` (starting_stock) but not explicitly tracked, the rule may not fully capture dependencies.  
- Alternative: `source_rows` could be generated by an unlisted tool, but the evidence rules out this possibility in this instance.  
**Caveat:** A single failure does not confirm `source_rows` are always required; it only establishes this case's dependency.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Prerequisite Dependency for `map_lines`**

**Supported Rule:**  
`map_lines` requires the presence of `account_index` as a prerequisite. If `account_index` is missing, attempting `map_lines` will void the candidate, as observed in trajectory **R16**.  

**Applicability:**  
This rule applies when `map_lines` is used in workflows where `account_index` is not yet produced. It is critical to ensure `index_accounts` is executed before `map_lines` to avoid voiding the candidate.  

**Untested Possibility:**  
The failure in **R16** might have been caused by other missing prerequisites (e.g., `source_rows` or `dictionary_attached`), but the observation explicitly rules out these as the cause. The presence of `source_rows` in the available outputs after step 4 (despite its absence in the initial state) suggests an inconsistency, but the voided candidate is directly tied to the absence of `account_index`.  

**Unresolved Cases:**  
- The presence of `source_rows` in the available outputs after step 4 contradicts the initial missing outputs, indicating potential tool-side errors or unaccounted dependencies.  
- While `account_index` is identified as a critical prerequisite, other untested dependencies (e.g., `dictionary_attached` or `period_expanded`) might also affect `map_lines` in different contexts.  

**Caveat:**  
This rule is provisional and derived from a single instance. It does not establish a universal "always" requirement but highlights a specific failure pattern in **R16**. Alternative explanations (e.g., tool-specific constraints) remain plausible.  

**Citation:**  
Trajectory **R16** demonstrates that missing `account_index` leads to a voided candidate during `map_lines`, confirming this dependency.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**Order of Operations for Aggregate Tool**  
- **Rule**: The `aggregate` tool must only be applied **after** `map_lines` has produced `mapped_rows`, as its execution voids the candidate when prerequisites are unmet.  
- **Applicability**: Valid when the target deliverable requires `mapped_rows` (e.g., reporting-line detail).  
- **Untested Possibility**: If `aggregate` depends on other outputs like `store_expanded` or `account_index`, its failure might stem from missing dependencies, not just `mapped_rows`.  
- **Evidence Rules Out**: Applying `aggregate` before `map_lines` (as in trajectory R17) directly causes candidate voiding, confirming `mapped_rows` is a prerequisite.  
- **Alternative Explanations**: The failure could also result from insufficient work units or incorrect tool ordering, but the trajectory explicitly ties the void to the `aggregate` step.  

### Observations:  
- **Trajectory R17** failed due to `aggregate` voiding the candidate, despite `account_index` being available.  
- `map_lines` was never executed, leaving `mapped_rows` unproduced, which aligns with the tool's dependency on it.  
- **Key Insight**: The sequence `index_accounts → aggregate` is invalid; `map_lines` must precede `aggregate` to satisfy the deliverable's requirement for `mapped_rows`.  

This skill emphasizes prioritizing `map_lines` for the required output before using `aggregate`, avoiding premature tool application.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Account Expansion Precedence**
- **Supported Rule**: Expanding the account group (`expand_account`) must occur before expanding other groups (e.g., `expand_store`, `expand_period`) to ensure the required output `account_expanded` is available for publication.  
- **Applicability**: This rule applies when the target deliverable explicitly requires `account_expanded` as a prerequisite for downstream operations (e.g., aggregation or mapping).  
- **Unresolved Case**: The trajectory did not test expanding `account` first, so the necessity of this order remains unverified. However, the evidence rules out completing the task without `account_expanded`.  
- **Alternative Explanation**: If `account_expanded` is not required, expanding other groups first might suffice, but this scenario explicitly mandates it.  

**Citation**: Trajectory `R18` failed publication due to missing `account_expanded`, confirming that its generation is critical. The sequence `expand_account → expand_store/period` is implied but untested.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Account Index Generation Dependency**

**Supported Rule**:  
To fulfill the "account_index" deliverable, the `index_accounts` tool must be executed **after** the `expand_account` operation. This ensures the batch index linking source accounts to supplier record keys is produced.  

**Applicability**:  
This rule applies when the target deliverable explicitly requires `account_index`, and the starting_stock includes `store_expanded`/`period_expanded` (required for group expansion). The `expand_account` tool must first open the account group before `index_accounts` can generate the index.  

**Observations**:  
- **Trajectory R19** failed to call `index_accounts`, leading to a rejected publication. The `account_index` output was missing, even though `account_expanded` was present.  
- The `inspect` step confirmed `account_expanded` was available, but the critical `index_accounts` step was omitted.  
- The terminal outcome explicitly rules out publishing without completing the required output (`account_index`).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `load_dictionary` or `map_lines` indirectly enable `index_accounts`?  
- **Evidence Rules Out**: The trajectory’s failure confirms that `index_accounts` is a mandatory step for `account_index`, independent of other tools.  

**Alternative Explanations**:  
- If `index_accounts` is skipped, the worksheet lacks the required output, leading to publication rejection.  
- The order of operations (e.g., expanding groups before indexing) is critical but not explicitly validated in this case.  

**Key Constraint**:  
Publication is irreversible and requires all target outputs to be present. Missing steps like `index_accounts` will void the candidate, as seen in R19.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **"Map Lines and Aggregate Before Publishing"**

**Supported Rules:**  
1. **Index Accounts First:** Begin with `index_accounts` to establish the batch index (`account_index`), which is a prerequisite for mapping.  
2. **Expand Required Groups:** Expand `period` and `account` groups (`expand_period`, `expand_account`) to unlock necessary data layers.  
3. **Map Lines:** Use `map_lines` to assign reporting lines to original postings, generating `mapped_rows`.  
4. **Aggregate Totals:** Apply `aggregate` to compute totals (`store_totals`) for the requested grouping keys.  
5. **Publish Only After Completing Required Outputs:** Ensure `source_rows` (or its prerequisite `mapped_rows`) and `store_totals` are available before calling `publish`.  

**Observations from Trajectory R20:**  
- The sequence `index_accounts → expand_period → expand_account → map_lines → aggregate → publish` was executed, but publication failed.  
- `source_rows` appeared in available outputs after step 3 (`expand_account`), yet the final `publish` step was rejected. This suggests **either**:  
  - **Unresolved Case:** `source_rows` might not be the correct required output (e.g., `mapped_rows` or another step was missing).  
  - **Untested Possibility:** `expand_store` or additional steps (e.g., `load_dictionary`) could be required to finalize the worksheet.  

**Evidence Rules Out:**  
- The trajectory’s failure does not invalidate the sequence of steps (e.g., `map_lines` and `aggregate` were performed).  
- The presence of `source_rows` in step 3 indicates it is not inherently tied to `map_lines` or `aggregate`.  

**Alternative Explanations:**  
- The required output might be `mapped_rows` instead of `source_rows`, or `source_rows` requires additional processing (e.g., `expand_store`).  
- The publication rejection could stem from missing prerequisites (e.g., `dictionary_attached` or `store_expanded` not being fully utilized).  

**Applicability:**  
This skill applies to workflows requiring mapping and aggregation but **does not guarantee success** due to untested dependencies (e.g., `expand_store` or output naming conventions). Always verify required outputs via `inspect` before publishing.
</trajectory_skill>