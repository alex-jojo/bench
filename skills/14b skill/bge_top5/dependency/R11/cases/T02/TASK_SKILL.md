<trajectory_skill id="R06">


### Provisional Skill: **Map Lines After Dictionary and Indexing for Reporting-line Detail**

**Supported Rules**  
- **Required Output Dependency**: To deliver `mapped_rows`, first attach the account dictionary (`load_dictionary`) and build the account index (`index_accounts`). These prerequisites enable `map_lines` to assign reporting lines to source accounts.  
- **Minimal Processing Path**: The trajectory confirms that `load_dictionary` → `index_accounts` → `map_lines` → `publish` completes the task in 4 calls, using the fewest steps. No expansions or aggregations were needed because `account_expanded`, `period_expanded`, and `store_expanded` were already in `starting_stock`.  

**Applicability**  
- This sequence applies when the deliverable is `mapped_rows` and the worksheet already contains expanded groups (`account_expanded`, etc.).  
- **Untested Possibility**: Could `index_accounts` precede `load_dictionary`? The evidence does not rule this out, but the successful trajectory used the order above.  
- **Ruled Out**: Expansions (`expand_account`, `expand_period`, `expand_store`) and aggregation (`aggregate`) were unnecessary here, as their outputs were already present in `starting_stock`.  

**Unresolved Cases**  
- Alternative paths (e.g., reordering `load_dictionary` and `index_accounts`) are not tested in this trajectory.  
- Whether `map_lines` could reuse partially completed outputs if interrupted is unspecified.  

**Cited Evidence**  
- Trajectory **R06** successfully achieved `mapped_rows` via the above steps, with `publish` accepting the worksheet.  
- Observations confirm `dictionary_attached` and `account_index` were prerequisites for `map_lines`.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment Workflow

**Established Rule**:  
When the required deliverable is `dictionary_attached`, the `load_dictionary` tool is both necessary and sufficient to complete the work order. This is confirmed by trajectory **R09**, where invoking `load_dictionary` produced the required output, enabling successful publication without additional steps.

**Applicability**:  
This rule applies when:  
- The target task explicitly requires attaching an account dictionary (`dictionary_attached`).  
- No prior operations (e.g., `index_accounts`, `map_lines`) are prerequisites, as seen in R09’s initial state.  

**Untested Possibilities**:  
- Whether alternative tools (e.g., `index_accounts`) could also generate `dictionary_attached` in different contexts.  
- If additional steps (e.g., `inspect` for validation) are required in cases with conflicting or missing prerequisites.  

**Evidence-Ruled-Out Cases**:  
- The need for `map_lines` or `aggregate` in this specific task, as their outputs (`mapped_rows`, `store_totals`) were irrelevant to the deliverable.  
- The necessity of expanding groups (`expand_account`, `expand_period`) beyond what was already provided in the starting stock.  

**Unresolved Cases**:  
A single example (R09) cannot confirm that `load_dictionary` is universally sufficient for all `dictionary_attached` tasks. Alternative workflows may exist if the starting stock lacks `account_expanded` or if the dictionary requires preprocessing.  

**Cited Trajectory**:  
- **R09**: `load_dictionary` directly satisfied the deliverable, bypassing unnecessary operations.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Mapping Workflow for Reporting-Line Assignment**

**Supported Rule:**  
When the deliverable requires `mapped_rows` (assigning reporting lines to source accounts), the sequence **expand_store → index_accounts → expand_period → map_lines → publish** is effective. This order ensures prerequisites like `source_rows` (from `expand_period`) and `account_index` (from `index_accounts`) are available before mapping.

**Applicability:**  
- **Required Output:** `mapped_rows` (as in this trajectory).  
- **Prerequisites:** `account_expanded`, `dictionary_attached`, and `base_worksheet` (initially supplied).  
- **Critical Steps:**  
  - `expand_store` and `expand_period` unlock structural data (`store_expanded`, `source_rows`).  
  - `index_accounts` links accounts to supplier records.  
  - `map_lines` applies reporting lines to postings.  

**Unresolved Cases:**  
- **Untested Possibilities:** Could `expand_account` or `load_dictionary` be reordered? Not ruled out here.  
- **Ruled Out:** Aggregation (`aggregate`) is unnecessary for this deliverable (target is `mapped_rows`, not `store_totals`).  

**Observations from R10:**  
- `expand_period` was required to generate `source_rows`, a prerequisite for `map_lines`.  
- `index_accounts` must precede `map_lines` to ensure account-to-record linkage.  
- Publication succeeded only after `mapped_rows` was explicitly produced.  

**Limitations:**  
This trajectory does not confirm whether alternative sequences (e.g., `expand_account` first) would also work. Further testing is needed to generalize beyond this case.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Account Index Dependency

**Observations:**  
- In trajectory **R12**, attempting `index_accounts` immediately voided the candidate and ended the order.  
- At the time of failure, the worksheet had `account_expanded` (from starting_stock) but **no evidence of `dictionary_attached`** (the output of `load_dictionary`).  
- The required output `account_index` was never produced, and the task failed despite completing expansions (`store_expanded`, `period_expanded`, `source_rows`).  

**Supported Rule:**  
To execute `index_accounts` successfully, **`load_dictionary` must be performed first** to attach the account dictionary (`dictionary_attached`). This is implied by the irreversible failure when `index_accounts` was called without this prerequisite.  

**Untested Possibility:**  
The failure might also depend on other prerequisites (e.g., `account_expanded` being incomplete or misaligned with the dictionary). However, the evidence **rules out** the possibility that `index_accounts` can proceed without `dictionary_attached`.  

**Alternative Explanations Preserved:**  
- The supplier’s batch might have contained incomplete account data, but this is not confirmed.  
- The `account_expanded` state might require further processing (e.g., mapping) before indexing, but the tool descriptions do not specify this dependency.  

**Applicability:**  
For tasks requiring `account_index`, prioritize `load_dictionary` before `index_accounts`. This aligns with the observed failure in R12 and the tool’s description of `index_accounts` as dependent on supplier record keys.  

**Unresolved Case:**  
Whether `map_lines` or other operations are required before `index_accounts` remains untested in this trajectory.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Prerequisite Validation for Dictionary Attachment

**Supported Rule:**  
The `load_dictionary` tool **requires** the `account_index` output to be present before it can succeed. This is inferred from the failure in trajectory R14, where `load_dictionary` caused a voided candidate despite being called after `expand_account` but before `index_accounts` was executed. The absence of `account_index` (produced by `index_accounts`) likely triggered the irreversible failure.

**Applicability:**  
- **Confirmed Dependency:** `load_dictionary` depends on `account_index`.  
- **Actionable Insight:** Always invoke `index_accounts` before `load_dictionary` to avoid voiding the candidate.  

**Unresolved Cases:**  
- Whether `expand_period` or `expand_store` are prerequisites for `map_lines` (not tested in this trajectory).  
- If `dictionary_attached` (a starting_stock item) interacts with `load_dictionary` differently than implied by the failure.  

**Observations Cited:**  
- In R14, `load_dictionary` failed after `expand_account` but before `index_accounts` (step 4).  
- The terminal state shows `account_index` was never generated, aligning with the missing prerequisite hypothesis.  

**Alternative Explanations Preserved:**  
- The failure might stem from a missing `dictionary_attached` prerequisite (though it was in starting_stock).  
- The `expand_account` output might have been insufficient for `load_dictionary` without additional preprocessing.  

**Rule Boundaries:**  
This skill applies only to cases where `load_dictionary` is used in conjunction with account-indexing workflows. It does not address other tools like `aggregate` or `map_lines` in this context.
</trajectory_skill>