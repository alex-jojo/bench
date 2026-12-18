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

<trajectory_skill id="R06">


### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rules**:  
1. **Dependency Order**: `index_accounts` → `load_dictionary` → `map_lines` → `publish` is required to produce `mapped_rows` for the deliverable.  
2. **Prerequisite Validation**: `account_index` and `dictionary_attached` must be generated before `map_lines` can assign reporting lines.  
3. **Final Step**: `publish` is valid only when `mapped_rows` is available and no prior steps void the candidate.  

**Observations**:  
- Trajectory R06 (synthetic) confirms that executing these steps in order achieves the target output (`mapped_rows`) with optimal efficiency (4 calls).  
- The sequence avoids voiding the candidate by ensuring no redundant operations (e.g., reapplying `index_accounts` after `map_lines`).  

**Untested Possibilities**:  
- Could alternative tools like `expand_*` groups interfere if not properly ordered?  
- Might `aggregate` or `inspect` be used to reduce calls in other contexts?  

**Evidence Rules Out**:  
- Using `map_lines` before `index_accounts` or `load_dictionary` would fail due to missing prerequisites.  
- Skipping `load_dictionary` would prevent dictionary attachment, invalidating `map_lines`.  

**Unresolved Cases**:  
- The trajectory does not test scenarios with missing `starting_stock` elements (e.g., `source_rows` absence).  
- No evidence addresses whether `expand_*` operations are mandatory for all work orders.  

**Applicability**: Valid for work orders requiring `mapped_rows` as the deliverable, provided `source_rows` and supplier batch are preloaded.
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

<trajectory_skill id="R11">


### Provisional Skill: **Account Expansion Requires Precedent Indexing and Dictionary Attachment**

**Supported Rules:**  
1. **Expand Account Dependency**: The `expand_account` tool requires the presence of `account_index` and `dictionary_attached` before execution.  
   - *Applicability*: Valid in cases where `account_expanded` is a target output (e.g., "Hand off the worksheet with original source account codes").  
   - *Evidence*: Trajectory R11 attempted `expand_account` after `index_accounts` (produces `account_index`) and `load_dictionary` (produces `dictionary_attached`), but the operation failed with a "candidate_void" status.  

2. **Irreversible Failure Handling**: If `expand_account` fails, the entire workflow is voided, necessitating reevaluation of prerequisites or tool order.  
   - *Applicability*: Critical for workflows dependent on group expansions (e.g., `account_expanded`, `period_expanded`).  
   - *Evidence*: Trajectory R11’s failure at step 4 terminated the order, confirming that irreversible failures in `expand_account` halt progress.  

**Unresolved Cases:**  
- **Untested Possibility**: Could `expand_account` require additional outputs (e.g., `base_worksheet` or `source_rows`) not explicitly listed in its prerequisites?  
- **Ruled Out**: The failure was not due to missing `base_worksheet` (already present) or incorrect tool order (as `index_accounts` and `load_dictionary` were completed prior).  

**Alternative Explanations:**  
- The failure might stem from a tool-specific constraint (e.g., `expand_account` cannot run if `account_index` is incomplete).  
- A missing prerequisite (e.g., a specific flag or metadata) could have invalidated the operation.  

**Caveat:** This skill is provisional; a single failure does not confirm an "always" rule. Further testing with varying prerequisites is required.
</trajectory_skill>