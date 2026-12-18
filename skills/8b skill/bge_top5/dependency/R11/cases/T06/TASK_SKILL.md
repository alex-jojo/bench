<trajectory_skill id="R02">


### Skill: Direct Store Expansion for Required Output  
**Rule**: When the target deliverable requires `store_expanded`, expand the store group directly without prerequisites.  
**Applicability**: Valid when `store_expanded` is the sole required output and no other grouping expansions (e.g., `account_expanded`, `period_expanded`) are needed.  
**Observations**:  
- Trajectory **R02** achieved success by expanding `store_expanded` directly after inspecting the worksheet, bypassing `account_expanded` and other steps.  
- The terminal outcome confirmed `store_expanded` as the correct output, with publication accepted.  
**Untested Possibility**: Expanding non-target groups (e.g., `account_expanded`) may not always be required, but this case rules out their necessity for the specific deliverable.  
**Alternative Explanation**: If other outputs (e.g., `mapped_rows`, `store_totals`) are required, additional steps may be needed. This skill does not apply to such cases.  

**Citation**: Trajectory R02 (step 3: `expand_store` → `store_expanded` achieved target output).
</trajectory_skill>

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

<trajectory_skill id="R07">


### Provisional Skill: Store Totals Generation via Sequential Processing  
**Supported Rule**: To produce `store_totals` for the deliverable "Deliver one signed total per period, store and reporting line," the sequence **`index_accounts` → `map_lines` → `aggregate`** is required, followed by `publish` once all prerequisites are met.  

**Applicability**:  
- **Tested**: The trajectory confirms that `index_accounts` (step 1) and `map_lines` (step 2) generate necessary intermediate outputs (`account_index`, `mapped_rows`), which are prerequisites for `aggregate` (step 3) to produce `store_totals`.  
- **Observations**:  
  - `index_accounts` and `map_lines` are critical for mapping data to reporting lines (as `mapped_rows` is a prerequisite for `aggregate`).  
  - `aggregate` directly produces the required `store_totals` output.  
  - `publish` is valid only after `store_totals` is available (step 4).  

**Unresolved Cases**:  
- **Alternative Orderings**: The trajectory does not test whether `expand_account`, `expand_period`, or `expand_store` (initially available) could affect the sequence. These expansions might be redundant or necessary in other contexts.  
- **Resource Constraints**: The example uses 4 calls and 4 work units, but the system might require additional steps if resources (e.g., work units) are limited.  

**Evidence Rules Out**:  
- **Irreversible Failures**: No failed steps in this trajectory, so no invalid sequences are documented.  
- **Redundant Operations**: Reusing pre-existing outputs like `account_expanded` and `period_expanded` avoids unnecessary calls, confirming that only missing outputs (e.g., `account_index`, `mapped_rows`, `store_totals`) must be processed.  

**Caveat**: This rule applies to the specific conditions of the trajectory (e.g., pre-existing `account_expanded`, `period_expanded`, and `store_expanded`). A single example cannot confirm universal validity.  

**Trajectory Reference**: R07 (synthetic, successful publication).
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: **Expanding Account, Store, and Period Groups Before Publication**

**Supported Rules:**  
To fulfill a work order requiring output with period, store, and source account details (e.g., `source_rows`), the following steps are necessary:  
1. **Expand** the `account`, `store`, and `period` groups using their respective tools (`expand_account`, `expand_store`, `expand_period`).  
2. **Publish** the worksheet only after all three expansions are completed.  

**Applicability:**  
This rule applies to work orders where the target deliverable explicitly requires period, store, and source account information. The trajectory **R08** demonstrates that these expansions are prerequisites for successful publication, as the `source_rows` output was only available after all three groups were expanded.  

**Unresolved Cases:**  
- **Order of expansions:** While the trajectory expanded `account` → `store` → `period`, the tools’ description allows reordering of independent operations. Further testing is needed to confirm if alternative sequences are valid.  
- **Missing prerequisites:** If any expansion tool is skipped (e.g., `expand_period`), publication fails, as evidenced by the terminal outcome of **R08**.  

**Evidence:**  
- **Trajectory R08** shows that expanding `account`, `store`, and `period` groups (steps 1–3) enabled the `source_rows` output, which was then published (step 4) without voiding the candidate.  
- The terminal outcome confirms **success_and_optimal** with **minimum_total_calls = 4**, validating the necessity of these steps.  

**Alternative Explanations:**  
- In other work orders, fewer expansions might suffice if the target deliverable does not require all three fields (e.g., omitting `period` if not needed).  
- The `account_index` and `dictionary_attached` starting outputs may provide partial data, but full expansion of groups is required to meet the target’s specificity.  

**Caveat:**  
This skill is provisional and derived from a single trajectory. It cannot establish universal rules (e.g., "always expand these groups") but identifies a valid sequence for this instance.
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