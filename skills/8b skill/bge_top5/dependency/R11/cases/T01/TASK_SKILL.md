<trajectory_skill id="R06">


### Provisional Skill: Reporting-Line Assignment Workflow

**Supported Rules:**  
1. **Dictionary Attachment First:** `load_dictionary` must precede `index_accounts` to establish the account mapping framework (observed in trajectory R06, step 1).  
2. **Indexing Before Mapping:** `index_accounts` is required before `map_lines` to link source accounts to reporting lines (trajectory R06, step 2 → step 3).  
3. **Publish When Mapped Rows Exist:** `publish` can be executed once `mapped_rows` is generated, as confirmed by the accepted publication in trajectory R06 (step 4).  

**Applicability:**  
These rules apply when the deliverable requires assigning reporting lines to source accounts, and the starting_stock includes `source_rows`, `account_expanded`, and other expanded groups.  

**Unresolved Cases:**  
- **Alternative Order of Expansions:** The trajectory did not test reordering `expand_account`, `expand_period`, or `expand_store`, which may or may not be required depending on data structure.  
- **Skipped Indexing:** If `index_accounts` is omitted, `map_lines` would fail (as it depends on the account index), but this was not tested here.  

**Caveats:**  
- This sequence succeeded in R06 but does not guarantee universal validity. For example, workflows requiring aggregation (`store_totals`) or dictionary detachment might differ.  
- The success of `publish` depends on `mapped_rows` being the sole required output, which may not hold in all deliverables.  

**Trajectory Reference:**  
- **R06** confirms the validity of `load_dictionary → index_accounts → map_lines → publish` for reporting-line assignment.  
- No evidence rules out alternative paths, but this sequence is optimal for the given deliverable.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Mapping Requires Prerequisite Expansions and Indexing**

**Supported Rules:**  
1. **Order Dependency:** `expand_store` and `expand_period` must precede `map_lines` to ensure data structure readiness.  
2. **Indexing Necessity:** `index_accounts` is a mandatory prerequisite for `map_lines` to assign reporting lines.  
3. **Publication Timing:** `publish` can only occur after `mapped_rows` is generated and all required outputs are available.  

**Applicability:**  
This sequence applies when the target deliverable is `mapped_rows`, and the starting_stock includes `base_worksheet`, `account_expanded`, and `dictionary_attached`. It assumes the need to expand store/period groups and build an account index.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_account` be omitted if `account_expanded` is already in starting_stock? The evidence does not rule this out, as the trajectory did not require it.  
- **Alternative Path:** If `period_expanded` is not needed, `expand_period` might be skipped, but this would depend on downstream requirements not observed here.  

**Cited Evidence:**  
Trajectory R10 successfully achieved the target by following `expand_store → index_accounts → expand_period → map_lines → publish`, with all steps validated as non-voided and publication accepted. This establishes the efficacy of the sequence but does not exclude other valid paths.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Account Index Creation Dependency Chain

**Supported Rule:**  
To produce the required `account_index`, the sequence **expand_store → expand_period → load_dictionary → map_lines → index_accounts** must be executed in order. Skipping any step in this chain risks voiding the candidate, as demonstrated in trajectory R12.

**Applicability:**  
This rule applies when the deliverable requires mapping source accounts to supplier keys, and the worksheet contains `base_worksheet` and `account_expanded` as starting outputs. The prerequisites for `index_accounts` include `source_rows` (generated via `expand_period`), `dictionary_attached` (via `load_dictionary`), and `mapped_rows` (via `map_lines`). 

**Unresolved Cases:**  
- The trajectory R12 failed at `index_accounts` due to missing `dictionary_attached` and `mapped_rows`, but the observation incorrectly listed `source_rows` as available after `expand_period`. This suggests ambiguity in how `source_rows` is generated (possibly via an unmodeled dependency).  
- The tool `load_dictionary` and `map_lines` were not executed in R12, leaving alternative explanations for why `index_accounts` failed (e.g., incomplete prerequisites, tool-specific constraints).  

**Citation:**  
Trajectory R12 (step 4) voided the candidate when `index_accounts` was applied without `dictionary_attached` and `mapped_rows`, confirming that these steps are prerequisites. The failure rules out the possibility of skipping them.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Mapping Original Postings to Reporting Lines

**Supported Rules:**  
1. **When the target deliverable is `mapped_rows`**, the required tool is `map_lines`, which assigns reporting lines to source accounts.  
2. **Prerequisites for `map_lines`**:  
   - `account_index` (built via `index_accounts`) must be available.  
   - `dictionary_attached` (from `load_dictionary`) must be present to map account codes to reporting lines.  
   - `source_rows` (supplied in `starting_stock`) must exist as the input dataset.  

**Applicability:**  
This rule applies when the work order explicitly requires `mapped_rows` as the deliverable, and the initial `starting_stock` includes `source_rows` and `dictionary_attached`. The `account_index` must be generated first to link supplier records to reporting lines.  

**Unresolved Cases:**  
- **Alternative Path**: If `aggregate` is mistakenly used (as in trajectory R17), it fails because `aggregate` produces `store_totals` (a grouping summary) rather than `mapped_rows`. This rules out `aggregate` as a valid step for the target deliverable.  
- **Missing Dependency**: If `dictionary_attached` is absent, `map_lines` cannot execute. However, the initial `starting_stock` includes `dictionary_attached`, so this is not a concern here.  

**Observations from Trajectory R17:**  
- The failed attempt to call `aggregate` (step 4) confirms that `aggregate` is irrelevant to the `mapped_rows` deliverable.  
- The successful execution of `index_accounts` (step 2) establishes that `account_index` is a necessary prerequisite for `map_lines`.  
- The absence of `map_lines` in the tool order highlights a critical missing step, which would have resolved the task if executed.  

**Conclusion:**  
The trajectory demonstrates that `map_lines` is the correct tool for generating `mapped_rows`, but its absence led to failure. The evidence rules out `aggregate` for this task, while confirming the necessity of `index_accounts` and `dictionary_attached` as prerequisites.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Account Index Generation Dependency**

**Supported Rule**:  
To fulfill a work order requiring `account_index`, the `index_accounts` tool must be executed **before** `publish`, as it is the sole producer of this output. Premature publication without this step results in rejection.

**Applicability**:  
This rule applies when the target output explicitly requires `account_index` (e.g., "Deliver the batch index linking each source account code to its supplier record key"). It is valid in scenarios where `index_accounts` is the only tool capable of generating this output.

**Unresolved Cases**:  
- If `account_expanded` (a prerequisite for `index_accounts`) is absent, the tool cannot execute. However, this trajectory assumes `account_expanded` is already available in `starting_stock`.  
- Alternative paths (e.g., using `map_lines` or `load_dictionary` first) may exist but are not tested here. The evidence rules out skipping `index_accounts` for this deliverable.

**Observations**:  
- **Trajectory R19** failed due to missing `account_index`, confirming that `index_accounts` is required.  
- The premature `publish` in step 4 was invalid, as the necessary output was not yet generated.  

**Caveat**:  
This rule does not preclude cases where `account_index` might be derived from other tools in different contexts. Further testing is needed to validate alternative workflows.
</trajectory_skill>