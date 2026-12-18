<trajectory_skill id="R02">


### Provisional Skill: **Account Expansion for Required Output**

**Supported Rule:**  
If the required output is `account_expanded`, perform the `expand_account` tool **after** an initial `inspect` step. Publishing can proceed once `account_expanded` is available, regardless of other expansions (e.g., `period_expanded`) performed earlier.  

**Applicability:**  
This rule applies when the target deliverable explicitly requires `account_expanded` and the starting_stock includes `account_index` (as in the example). It assumes the worksheet already contains the supplier's batch and `base_worksheet`.  

**Unresolved Cases:**  
- **Order of Expansions:** The trajectory shows `expand_period` was performed before `expand_account`, but the required output was achieved. This suggests that other expansions (e.g., `period_expanded`) may be optional or context-dependent, though their necessity is not ruled out for other workflows.  
- **Missing Prerequisites:** If `account_index` is absent from starting_stock, `expand_account` would fail (as it relies on it). However, the example assumes `account_index` is preloaded.  

**Observations from Trajectory R02:**  
- `inspect` confirmed available outputs (`account_index`, `base_worksheet`).  
- `expand_account` produced `account_expanded`, satisfying the required output.  
- `publish` succeeded after `account_expanded` was generated, validating the rule.  

**Alternative Explanations:**  
- The `expand_period` step might have been a redundant or context-specific action (e.g., to meet broader reporting requirements).  
- The absence of `map_lines` or `load_dictionary` suggests the deliverable did not require mapping or dictionary attachment, which could vary per task.  

**Caveat:**  
This rule is **not generalizable** to all cases. For example, if `account_expanded` depends on additional prerequisites (e.g., `dictionary_attached`), the rule would fail. Always verify available_outputs before applying `expand_account`.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Group Expansion for Source Rows Availability

**Supported Rule**:  
When the required deliverable is `source_rows` and the starting_stock includes `account_index` and `dictionary_attached`, expanding the outermost groups (`expand_account`, `expand_period`, `expand_store`) in sequence will make `source_rows` available for publication. This approach achieves the target in 4 calls, avoiding unnecessary steps like `map_lines` or `aggregate`.

**Applicability**:  
This rule applies specifically to work orders where:  
1. `source_rows` is the required output.  
2. `account_index` and `dictionary_attached` are already present in starting_stock.  
3. The deliverable does not require mapping or aggregation (e.g., `source_rows` is directly accessible via group expansion).  

**Unresolved Cases**:  
- **Alternative Paths**: If `source_rows` is not available after group expansion (e.g., in a different trajectory), additional steps like `map_lines` or `load_dictionary` may be required.  
- **Group Dependencies**: The order of expansion (e.g., `expand_period` before `expand_account`) may vary based on nested group structures, which are not universally predictable.  

**Evidence**:  
- Trajectory **R08** demonstrates that expanding `account`, `period`, and `store` groups sequentially (steps 1–3) results in `source_rows` becoming available (step 3), enabling successful publication (step 4).  
- The terminal outcome confirms this path is optimal (`minimum_total_calls` = 4, `success_and_optimal` = true).  

**Caveat**:  
This rule is provisional and instance-specific. It does not establish an "always" rule, as other configurations (e.g., missing `account_index` or requiring mapping) would necessitate different processing steps.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: **Account Index Generation via Store Expansion**

**Supported Rules:**  
1. **Prerequisite Expansion:** To produce `account_index`, the `expand_store` tool must be applied first to generate `source_rows`. This is inferred from the trajectory where `source_rows` became available after `expand_store` (Step 2), enabling subsequent `index_accounts` (Step 3).  
2. **Direct Mapping:** Once `source_rows` is available, `index_accounts` directly produces `account_index` (Step 3), fulfilling the work order's target.  
3. **Publication Timing:** `publish` should be called immediately after `index_accounts` completes, as demonstrated in Step 4, where publication was accepted without requiring intermediate aggregation or mapping steps.  

**Applicability:**  
This rule applies when the starting_stock includes `account_expanded` and `period_expanded` (as in this instance), and the required output is `account_index`. It assumes `source_rows` is a hidden prerequisite for `index_accounts`, which is not explicitly stated in the tool descriptions but is inferred from the trajectory.  

**Unresolved Cases:**  
- **Alternative Prerequisites:** Could `expand_account` or `expand_period` be required in other scenarios? The evidence rules this out here, as those expansions were already present in `starting_stock`.  
- **Order Flexibility:** Could `index_accounts` be applied before `expand_store`? The trajectory’s success rules this out, as `source_rows` was not available prior to Step 2.  
- **Tool Redundancy:** Could `map_lines` or `aggregate` be used instead of `index_accounts`? The trajectory’s publication of `account_index` directly contradicts this, indicating `index_accounts` is the sole valid path.  

**Citation:**  
Trajectory ID: `R09` (synthetic). Observations confirm `source_rows` dependency and the direct mapping of `index_accounts` to `account_index`. The terminal outcome (`task_success`: `true`) validates the efficacy of this sequence.  

**Note:** This skill is provisional and cannot generalize to cases where `source_rows` is absent or where additional expansions (e.g., `account`, `period`) are required.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Dictionary Attachment and Mapping Lines for Reporting-Line Assignment**

**Supported Rules:**  
1. **Load the dictionary** (`load_dictionary`) is a prerequisite for mapping operations, as it attaches the account dictionary to the workbook.  
2. **Map lines** (`map_lines`) must be executed **before** attempting aggregation (`aggregate`) to produce the required output `mapped_rows`.  
3. **Aggregate** is irrelevant for the deliverable `mapped_rows` and should not be used prematurely, as it requires `mapped_rows` as an input (which is not available until `map_lines` is completed).  

**Applicability:**  
- This skill applies to work orders requiring `mapped_rows` as the deliverable.  
- It assumes the starting stock includes `source_rows`, `account_index`, and `dictionary_attached` (via `load_dictionary`).  

**Unresolved Cases:**  
- The trajectory does not test whether `map_lines` is the only required step or if further operations (e.g., `expand_*` tools) are needed.  
- The failure of `aggregate` in the trajectory does not definitively rule out its use in other contexts (e.g., if `mapped_rows` were a prerequisite for aggregation).  

**Citations:**  
- **Trajectory R17** shows `load_dictionary` succeeds (step 2), but `aggregate` fails (step 4) due to missing prerequisites, ruling out premature aggregation.  
- The absence of `map_lines` in the trajectory’s steps highlights its necessity for producing `mapped_rows`, which is the target deliverable.  

**Alternative Explanations:**  
- The failure of `aggregate` could stem from missing inputs (e.g., `mapped_rows` not yet available) rather than the tool itself.  
- If `map_lines` were skipped, the deliverable `mapped_rows` would remain unproduced, necessitating its inclusion in the workflow.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Direct Publication of Source Rows After Group Expansion**

#### **Supported Rules**  
1. **Group Expansion Necessity**: Expanding the `account` and `store` groups is sufficient to unlock the `source_rows` output, which meets the deliverable requirement of "one original posting per row with period, store, source account, and signed amount."  
   - **Applicability**: When `source_rows` is listed as the required output and `period_expanded` is already in `starting_stock`, expanding `account` and `store` groups directly enables `source_rows` availability.  
   - **Evidence**: In trajectory `R20`, `source_rows` appeared in `available_outputs` after step 3 (expanding `store`). This suggests that `source_rows` is a derived output of the expanded groups, bypassing the need for intermediate steps like `map_lines` or `aggregate`.  

2. **Avoid Unnecessary Processing**: Steps such as `map_lines` and `aggregate` are not required if the deliverable (`source_rows`) is already available via group expansion.  
   - **Applicability**: If `source_rows` is present in `available_outputs` after group expansions, further processing (e.g., mapping or aggregation) is redundant and increases call count.  
   - **Evidence**: Trajectory `R20` included `map_lines` and `aggregate` before publication, which likely contributed to the rejected submission (`task_success`: false).  

3. **Publication Timing**: Publish immediately after unlocking the required output (`source_rows`) to minimize calls and avoid irreversible failures.  
   - **Applicability**: If `source_rows` is available and meets the deliverable criteria, publication should occur without additional processing.  
   - **Evidence**: Trajectory `R20` attempted publication after unnecessary steps, leading to a rejected submission. Direct publication after group expansion (step 3) would have been optimal.  

#### **Unresolved Cases**  
- **Alternative Explanation for `source_rows` Availability**: The appearance of `source_rows` after expanding `store` might depend on the interplay between `account_index` and `period_expanded`, which were already in `starting_stock`. Further testing is needed to confirm if all deliverables are satisfied by `source_rows` alone.  
- **Irreversible Failures**: While the trajectory did not encounter irreversible failures, the rejection of publication (`publication_rejected`) highlights that even non-fatal errors (e.g., missing outputs) can invalidate submissions.  

#### **Key Takeaway**  
This trajectory demonstrates that group expansions (`expand_account`, `expand_store`) can directly unlock the required output (`source_rows`), making subsequent steps like `map_lines` or `aggregate` unnecessary. The skill emphasizes prioritizing direct publication when deliverables are already available, avoiding redundant processing.
</trajectory_skill>