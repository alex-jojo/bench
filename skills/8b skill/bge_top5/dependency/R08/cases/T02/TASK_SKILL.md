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

<trajectory_skill id="R04">


### Skill: Dictionary Attachment and Publication  
**Supported Rule**: When the required output is `dictionary_attached` and the starting_stock includes `base_worksheet` and `account_index`, the correct action is to call `load_dictionary` immediately, followed by `publish` to complete the task. This sequence avoids unnecessary steps (e.g., expansions or mappings) that are not prerequisites for the deliverable.  

**Applicability**: Valid for work orders requiring only the attachment of an account dictionary, where the base worksheet and account index are already available.  

**Unresolved Cases**:  
- **Untested Possibility**: If additional grouping expansions (e.g., `expand_account`, `expand_period`) were required in other scenarios, they might be necessary for downstream steps. However, this trajectory demonstrates that such expansions are not needed for the `dictionary_attached` deliverable.  
- **Alternative Explanation**: The `inspect` step before `load_dictionary` ensures no prior operations void the candidate, but this is a general safeguard rather than a specific dependency.  

**Evidence**:  
- **Trajectory R04** confirms that `load_dictionary` produces the required output without prerequisites (no irreversibility or failure).  
- **Publication Success**: The terminal state shows the deliverable was accepted with minimal calls (2 steps), validating the efficiency of this approach.  

**Limitation**: This rule applies only to the specific conditions in this instance. Other work orders with different deliverables (e.g., requiring aggregations or mappings) may necessitate additional steps.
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