<trajectory_skill id="R05">


### Provisional Skill:  
**Sequence for Generating `mapped_rows`**:  
1. **Index Accounts** (`index_accounts`) to create `account_index` (required for mapping).  
2. **Expand Period** (`expand_period`) to unlock `source_rows` (necessary for assigning reporting lines).  
3. **Map Lines** (`map_lines`) to produce `mapped_rows` (directly meets the deliverable requirement).  
4. **Publish** (`publish`) once `mapped_rows` is available.  

**Observations**:  
- The trajectory confirms that `index_accounts` and `expand_period` are prerequisites for `map_lines` in this case.  
- The success of this sequence (4 calls, optimal efficiency) validates the dependency chain under the recorded conditions.  

**Untested Possibilities**:  
- Alternative orderings (e.g., expanding `store` before `period`) might work in different contexts but are not ruled out here.  
- Skipping `expand_period` could fail if `source_rows` depends on period expansion.  

**Reservations**:  
- This sequence is specific to the trajectory’s conditions (e.g., `source_rows` requiring period expansion).  
- A single example cannot confirm this is the only valid path for all scenarios.  

**Citation**: Trajectory `R05` (synthetic, optimal calls: 4) demonstrates the validity of this sequence under the given constraints.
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