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