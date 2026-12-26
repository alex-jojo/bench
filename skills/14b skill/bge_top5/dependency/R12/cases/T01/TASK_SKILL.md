<trajectory_skill id="R01">


### Provisional Skill: Account Expansion for Handoff

**Supported Rule**:  
When the required deliverable is `account_expanded` (e.g., "Account handoff" task), use the `expand_account` tool to generate the output. Confirm availability via `inspect` before publishing.  

**Applicability**:  
- **Required Output**: If the work order specifies `account_expanded` as the target, this rule applies.  
- **Prerequisite Check**: Ensure `expand_account` is unvoided and no prior operation has already produced `account_expanded`.  

**Observations from Trajectory R01**:  
- The `expand_account` tool successfully generated `account_expanded` (Step 2).  
- Inspection confirmed the output was available (Step 3).  
- Publication succeeded after meeting the required output (Step 4).  

**Untested Possibilities**:  
- Alternative methods to achieve `account_expanded` (e.g., via `index_accounts` or `load_dictionary`) were not tested in this case.  

**Ruled Out by Evidence**:  
- The task did not require `mapped_rows`, `store_totals`, or other outputs, so steps like `map_lines` or `aggregate` were unnecessary here.  

**Unresolved Cases**:  
- No evidence confirms whether `expand_account` is universally required for all `account_expanded` tasks (e.g., if prerequisites like `dictionary_attached` are missing).  

**Caveat**:  
A single example cannot establish an "always" rule. This skill applies to this instance but may require adaptation if other dependencies (e.g., account dictionaries) are involved.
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

<trajectory_skill id="R08">


### Provisional Skill: Expanding Key Groups for Source Rows

**Supported Rule**:  
Expanding the account, store, and period groups (`expand_account`, `expand_store`, `expand_period`) is necessary to generate the `source_rows` required for the deliverable "Deliver one original posting per row with its period, store, source account and signed amount." This sequence was sufficient to enable successful publication in trajectory **R08**.

**Applicability**:  
- **Observations**: In **R08**, `source_rows` became available only after expanding all three groups (`account`, `store`, `period`), which were initially missing. The publication succeeded immediately after these expansions, indicating they fulfilled the deliverable's requirements.  
- **Resource Use**: The steps used 3 work units (out of 7 allocated) and 3 calls, aligning with the optimal efficiency of 1.0 for this task.

**Unresolved Cases**:  
- **Untested Possibilities**: Alternative sequences (e.g., reordering expansions, using `map_lines` or `aggregate` earlier) or combinations with other tools (e.g., `load_dictionary`, `index_accounts`) are not ruled out. This trajectory did not test these variations.  
- **Limitations**: A single example cannot confirm that these expansions are *always* required. For instance, if `source_rows` were already present in the base worksheet, skipping expansions might be valid. However, the evidence here rules out omitting these steps in this specific case, where `source_rows` were initially missing.

**Key Takeaway**:  
In scenarios where `source_rows` are not preloaded, expanding the account, store, and period groups is a critical path to meet the deliverable. However, other configurations may exist and require further testing.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Account Index Handoff Workflow

**Supported Rule:**  
To generate the `account_index` output, **expanding the period group** (`expand_period`) is required to unlock `source_rows`, which serves as a prerequisite for the `index_accounts` operation. This sequence was validated in trajectory **R09**, where `expand_period` was called before `index_accounts` to satisfy the missing `source_rows` dependency.

**Applicability:**  
This rule applies when the required deliverable is the `account_index` and the initial worksheet lacks `source_rows`. The trajectory confirms that `expand_period` is a viable method to obtain `source_rows`, enabling subsequent indexing. However, the evidence does not confirm whether other expansions (e.g., `expand_account`, `expand_store`) could also provide `source_rows` in alternative scenarios.

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_account` or another tool also generate `source_rows`? The evidence does not rule this out but also does not confirm it.  
- **Limitation:** This rule is specific to the observed dependency in trajectory R09. A single example cannot establish an *always* rule, and alternative paths may exist depending on worksheet configuration.  

**Observations from R09:**  
- `source_rows` were absent initially but became available after `expand_period` was executed.  
- `index_accounts` succeeded only after `source_rows` were present.  
- Publication was accepted once `account_index` was generated, confirming the deliverable was met.  

**Preserved Alternatives:**  
Other workflows (e.g., reordering operations, using different expansions) remain untested and should not be excluded without further evidence.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: **Expand Store Group After Mapping**

**Supported Rule:**  
To successfully expand a store group (`expand_store`), the worksheet must first have completed the `map_lines` operation, which produces `mapped_rows`. This is inferred from the failure in trajectory **R11**, where `expand_store` was attempted before `map_lines`, leading to an irreversible void. The system likely requires `mapped_rows` as a prerequisite for expanding groups, as mapping prepares the data structure for aggregation or expansion.

**Applicability:**  
- **Required for `expand_store`:** If `mapped_rows` is not present, `expand_store` will fail (as observed in R11).  
- **Order Dependency:** `map_lines` must precede `expand_store` in the workflow to avoid voiding the candidate.  

**Unresolved Cases:**  
- Whether `expand_store` could succeed if `map_lines` is skipped but `source_rows` are otherwise valid (e.g., if mapping is not strictly required). This remains untested in the provided trajectory.  
- Whether other operations (e.g., `index_accounts` or `load_dictionary`) indirectly satisfy prerequisites for `expand_store`.  

**Evidence from R11:**  
- Attempting `expand_store` with available outputs `["account_index", "base_worksheet", "dictionary_attached"]` (but no `mapped_rows`) resulted in a void.  
- The system’s feedback rules out `expand_store` as a valid action in this state, confirming the dependency on `mapped_rows`.  

**Alternative Explanations (Unruled Out):**  
- The failure might also depend on untested conditions, such as missing `source_rows` or incomplete `account_index` data. However, the trajectory does not confirm these as the root cause.  

**Actionable Insight:**  
Always perform `map_lines` before `expand_store` to ensure the worksheet meets the prerequisite state for expanding groups.
</trajectory_skill>