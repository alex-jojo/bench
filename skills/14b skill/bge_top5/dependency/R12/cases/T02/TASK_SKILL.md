<trajectory_skill id="R04">


### Provisional Skill: Dictionary Attachment Workflow

**Supported Rules:**
- When the required output is `dictionary_attached` and it is missing from `available_outputs`, use `load_dictionary` to attach the account dictionary. This is sufficient to satisfy the deliverable if no further processing is required.
- Confirm `dictionary_attached` is present via `inspect` before publishing to ensure the worksheet meets the target.

**Applicability:**
- This applies to tasks where the sole deliverable is attaching a dictionary (e.g., `title: "Dictionary handoff"`). No expansions, mappings, or aggregations are needed in this case.

**Unresolved Cases:**
- The trajectory included redundant `inspect` steps. While harmless, they are unnecessary if `load_dictionary` is known to complete the deliverable directly. Further testing is needed to confirm whether `inspect` can be omitted in similar scenarios.

**Observations from Trajectory R04:**
- `load_dictionary` successfully produced `dictionary_attached` (observed in step 2).
- `publish` was accepted after confirming `dictionary_attached` was available (step 4).
- Other tools (e.g., `expand_account`, `aggregate`) were irrelevant here, as the deliverable did not require them.

**Evidence Rules Out:**
- The need for expansions or mappings when the deliverable is solely `dictionary_attached`.

**Untested Possibility:**
- Whether `inspect` can be skipped entirely if `load_dictionary` is applied directly, assuming `dictionary_attached` is the only missing output.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: *Map Lines After Dictionary Load and Period Expansion*

**Supported Rule**:  
When the deliverable requires `mapped_rows` and `source_rows` are exposed via `expand_period`, the sequence **load_dictionary → expand_period → map_lines → publish** completes the task in 4 calls (minimum required). This leverages pre-existing `account_index` and avoids redundant expansions (e.g., `expand_account`/`expand_store` were unnecessary here).

**Applicability**:  
- **Prerequisites**:  
  - `dictionary_attached` (via `load_dictionary`) must precede `map_lines` if not already in `starting_stock`.  
  - `source_rows` must be exposed by expanding a group (here, `expand_period` sufficed).  
- **Output Dependency**: `map_lines` directly produces `mapped_rows`, satisfying the deliverable.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` or `expand_store` also expose `source_rows` in other scenarios? (Not ruled out here; this trajectory only tested `expand_period`).  
- **Alternative Paths**: If `source_rows` are already present in `starting_stock`, `load_dictionary` and `map_lines` might suffice without expansion.  

**Evidence from Trajectory R05**:  
- `load_dictionary` (step 1) ensured dictionary attachment.  
- `expand_period` (step 2) revealed `source_rows`, enabling `map_lines` (step 3) to generate `mapped_rows`.  
- `publish` (step 4) succeeded with no further steps needed.  

**Caution**: A single example cannot confirm that `expand_period` is universally required for `source_rows` or that other expansions are redundant.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting-line Assignment Workflow

**Supported Rule:**  
To deliver original postings with reporting lines assigned, **index_accounts** → **load_dictionary** → **map_lines** is a necessary sequence. This produces `mapped_rows`, enabling publication.  

**Applicability:**  
- **Required Output:** `mapped_rows` (explicitly named in the work order).  
- **Prerequisites:** `source_rows` (supplied in starting_stock), and no prior `account_index` or `dictionary_attached` (initially missing).  
- **Observations from R06:**  
  - `index_accounts` creates `account_index` (step 1).  
  - `load_dictionary` attaches the account dictionary (step 2).  
  - `map_lines` generates `mapped_rows` (step 3).  
  - `publish` succeeds once `mapped_rows` is available (step 4).  

**Unresolved Cases:**  
- **Untested Possibilities:**  
  - Could `expand_account` or `expand_period` be required if `source_rows` lacked account/period details?  
  - Might `inspect` be needed to confirm prerequisites before `map_lines`?  
- **Evidence-Ruled-Out Possibilities:**  
  - **No need for `aggregate`** (target is `mapped_rows`, not `store_totals`).  
  - **No need for expansions** (`account_expanded`, etc., were already in starting_stock).  

**Alternative Explanations:**  
- If `account_index` or `dictionary_attached` were pre-existing, steps 1–2 could be skipped.  
- If `map_lines` failed, `inspect` might reveal missing prerequisites (e.g., incomplete `account_index`).  

**Trajectory Reference:**  
- **R06** confirms the 3-step workflow (index → load → map) achieves the deliverable with minimal calls.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Dictionary Attachment Precondition

**Supported Rule**:  
To attach the account dictionary (`dictionary_attached`), the `load_dictionary` tool must be used **only when the dictionary is already available** on the worksheet. The trajectory shows that attempting `load_dictionary` without the dictionary present voids the candidate, confirming this dependency.

**Applicability**:  
- **Required**: Verify dictionary availability via `inspect` before invoking `load_dictionary`.  
- **Evidence**: In trajectory **R12**, the `load_dictionary` call failed because the dictionary was not in the initial `starting_stock` or made available by prior steps.  

**Untested Possibility**:  
Whether `index_accounts` (producing `account_index`) is a prerequisite for `load_dictionary` remains unconfirmed. The trajectory did not attempt this sequence.  

**Unresolved Cases**:  
- No evidence confirms if the dictionary becomes available through other operations (e.g., `expand_account`).  
- The task’s "Hand off the worksheet with the correct account dictionary" may require the dictionary to be supplied externally, but this is not explicitly documented in the tool descriptions.  

**Observations from R12**:  
- `load_dictionary` failed irreversibly when called without the dictionary in `available_outputs`.  
- `inspect` revealed no prior dictionary attachment, confirming the missing prerequisite.  

**Conclusion**:  
Dictionary attachment depends on prior availability. Future tasks should prioritize verifying this condition before calling `load_dictionary`.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Dictionary Attachment Protocol

**Supported Rule:**  
To fulfill a work order requiring `dictionary_attached`, the `load_dictionary` tool must be invoked explicitly. This is the only path to produce the required output, as no other tool generates it. The trajectory confirms this: the failed publication in step 4 occurred because `dictionary_attached` was never created (observed in step 4's `available_outputs` list).

**Applicability:**  
- **Mandatory Step:** `load_dictionary` is required when `dictionary_attached` is a target output.  
- **Prerequisites:** No prior expansions (e.g., `expand_account`, `expand_store`) are confirmed as prerequisites in this case, as they were already in `starting_stock`.  

**Unresolved Cases:**  
- **Untested Possibility:** Whether `expand_account` or `expand_store` might be prerequisites for `load_dictionary` (not ruled out by this trajectory).  
- **Alternative Explanation:** The supplier’s batch might already include the dictionary, but the trajectory shows it was not present in `starting_stock` (initial `available_outputs` omitted `dictionary_attached`).  

**Evidence from Trajectory R19:**  
- Step 4’s failed publication confirms the absence of `dictionary_attached` as the root cause.  
- The `load_dictionary` tool was never called, despite being in the `listed_tool_order`.  

**Conclusion:**  
Always invoke `load_dictionary` when `dictionary_attached` is required. Avoid redundant expansions unless `starting_stock` lacks them. This trajectory does not confirm whether other expansions are needed, but it definitively rules out skipping `load_dictionary`.
</trajectory_skill>