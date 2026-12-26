<trajectory_skill id="R04">


### Provisional Skill: Index Accounts for Account Index Delivery

**Supported Rule**:  
When the required output is `account_index` and the starting stock includes `dictionary_attached`, the `index_accounts` tool is sufficient to complete the work order. This is evidenced by trajectory **R04**, where `index_accounts` was applied directly after inspection, producing the required `account_index` and enabling successful publication.

**Applicability**:  
This rule applies to work orders targeting the delivery of an account index, provided the workbook already includes the supplier's dictionary (`dictionary_attached`). No prior expansions (e.g., `expand_account`, `expand_store`) or mappings (`map_lines`) were required in this case.

**Unresolved Cases**:  
- **Untested Possibilities**: Whether `index_accounts` depends on unmentioned prerequisites (e.g., pre-processing of `source_rows` or `account_expanded`). The trajectory did not test scenarios where `dictionary_attached` was missing or where additional expansions were required.  
- **Ruled Out by Evidence**: The need for `map_lines` or `aggregate` in this specific case is ruled out, as their outputs (`mapped_rows`, `store_totals`) were not required for the deliverable.  

**Caveat**:  
A single example cannot establish an "always" rule. While `index_accounts` succeeded here, other configurations (e.g., missing `dictionary_attached`, nested group expansions) may require additional steps. Alternative explanations (e.g., `index_accounts` relying on implicit data in `base_worksheet`) remain plausible but untested.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Load Dictionary, Index Accounts, Map Lines, Publish**

#### Supported Rules:
1. **Prerequisite Order**: When the required output is `mapped_rows`, first attach the account dictionary (`load_dictionary`), then build the account index (`index_accounts`), followed by mapping lines (`map_lines`). This sequence ensures dependencies (e.g., `account_index` for `map_lines`) are satisfied before final publication.
2. **Publication Trigger**: Publish immediately after generating `mapped_rows` if the worksheet meets the deliverable, as confirmed by `terminal.task_success` in this case (trajectory R06).

#### Applicability:
- **Observed Conditions**: Starting stock includes `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`). No expansions were needed, as they were already present.
- **Resource Constraints**: Sufficient work units (7 initially) to complete the sequence without exhaustion.

#### Unresolved Cases:
- **Alternative Paths**: If `account_expanded` or other groups were missing from starting stock, expansions (`expand_account`, `expand_period`, etc.) might be required first. This case does not test such scenarios.
- **Dictionary Dependency**: Assumes `load_dictionary` is always required for `index_accounts`. If the dictionary were pre-attached, this step could be skipped.

#### Evidence:
- Trajectory R06 successfully completed with 4 calls: `load_dictionary` → `index_accounts` → `map_lines` → `publish`.
- Observations confirm `mapped_rows` were generated and accepted via publication, with no irreversibly failed steps.

#### Untested Possibilities:
- Whether `load_dictionary` can be skipped if the dictionary is already attached (e.g., in starting stock).
- Whether `map_lines` could be reordered with other operations if dependencies change.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule:**  
Attaching the account dictionary via `load_dictionary` is sufficient to fulfill a work order targeting `dictionary_attached` when no other prerequisites are required. Observations from trajectory **R09** confirm that executing `load_dictionary` directly produces the required output and enables successful publication.

**Applicability:**  
This rule applies when the worksheet already contains necessary expansions (e.g., `account_expanded`, `store_expanded`) and the target deliverable is solely `dictionary_attached`. The trajectory shows that intermediate steps like `expand_period` or `inspect` are not strictly required for this specific task, though they may be part of broader workflows.

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative methods (e.g., reusing existing outputs, skipping expansions) might also achieve `dictionary_attached` but were not tested here.  
- **Evidence-Ruled-Out Cases:** Steps like `map_lines` or `aggregate` are unnecessary for this task, as their outputs (`mapped_rows`, `store_totals`) were not required for publication in this instance.  

**Preserved Alternatives:**  
The trajectory does not confirm whether `load_dictionary` is universally required for all `dictionary_attached` tasks. Other scenarios might involve prerequisites (e.g., `index_accounts`) or dependencies on unmapped data.  

**Cited Trajectory:**  
- **R09** demonstrates that `load_dictionary` alone suffices for the target `dictionary_attached`, with no irreversibly failed steps or conflicting operations.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill for Work Order `ledger-r03-training-10`

**Supported Rule:**  
To deliver *reporting-line detail* (i.e., `mapped_rows`), **expand_account** and **index_accounts** must be completed before **map_lines**, and **expand_period** must be completed to expose `source_rows` as a prerequisite for mapping.  

**Applicability:**  
- **expand_account** and **index_accounts** establish account linkage (via `account_index`) required for mapping.  
- **expand_period** unlocks `source_rows`, which is mandatory for **map_lines** to operate.  
- **map_lines** directly produces the required `mapped_rows` output.  
- **publish** is valid only after `mapped_rows` is available.  

**Observations from Trajectory R10:**  
- `account_expanded` and `account_index` were prerequisites for mapping.  
- `source_rows` became available only after **expand_period** was applied.  
- **map_lines** succeeded only after all dependencies were met.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether **load_dictionary** or **expand_store** could be omitted in other configurations (not required here).  
- **Ruled Out:** Use of **aggregate** or **publish** before `mapped_rows` was generated (would void the candidate).  

**Unresolved Cases:**  
- No evidence confirms whether **index_accounts** depends on **load_dictionary** (dictionary attachment was present but unused).  
- No evidence confirms if **expand_account** and **expand_period** could be reordered without failure.  

**Trajectory Evidence:**  
- Steps 1–5 (R10) confirm the sequence: `expand_account` → `index_accounts` → `expand_period` → `map_lines` → `publish`.  
- Terminal success validates that this sequence meets the deliverable with minimal calls.  

**Alternative Explanations Preserved:**  
- Other paths (e.g., using **aggregate** first) might fail due to missing prerequisites.  
- The role of `dictionary_attached` in this case remains unproven (not used in the successful path).
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Account Index Prerequisite

**Observations:**  
In trajectory R12, attempting `index_accounts` immediately voided the candidate after expanding `account` and `period` groups but **without** first attaching the account dictionary via `load_dictionary`. This suggests the `index_accounts` tool requires the dictionary to be attached before processing.

**Supported Rule:**  
To execute `index_accounts` successfully, the `load_dictionary` tool must be applied first to attach the account dictionary to the workbook. This is inferred from the failure to produce `account_index` when `load_dictionary` was omitted.

**Applicability:**  
This rule applies when the target output is `account_index` and the worksheet lacks the `dictionary_attached` state. The failure in R12 confirms that missing this prerequisite voids the candidate.

**Unresolved Cases:**  
- Whether `expand_account` alone (without `load_dictionary`) could suffice for `index_accounts` (untested in this case).  
- If other tools (e.g., `map_lines`) might indirectly satisfy this dependency (not observed here).  

**Cited Evidence:**  
- Trajectory R12: `index_accounts` failed after `expand_account` and `expand_period`, but `load_dictionary` was never called.  
- The `load_dictionary` tool explicitly produces `dictionary_attached`, which is not listed in the initial `starting_stock` or `available_outputs` at the time of failure.
</trajectory_skill>