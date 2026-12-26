<trajectory_skill id="R04">


**Provisional Skill:**  
When the required output is `dictionary_attached` and the starting_stock includes `account_index`, the `load_dictionary` tool must be used to attach the account dictionary. This is supported by trajectory `R04`, where `load_dictionary` was applied, producing `dictionary_attached` and enabling successful publication.  

**Observed Rules:**  
1. **Necessity of `load_dictionary`:** The tool is the only method that generates `dictionary_attached`, which is required for the task. No other tool in the public interface produces this output.  
2. **Publication Dependency:** Once `dictionary_attached` is achieved, `publish` is valid, as seen in step 4 of `R04`, where publication was accepted after the dictionary was loaded.  

**Untested Possibility:**  
Could an alternative tool (e.g., `map_lines` or `aggregate`) indirectly attach the dictionary via a chain of operations? The evidence rules this out, as no tool besides `load_dictionary` produces `dictionary_attached`.  

**Alternative Explanations:**  
- The `inspect` step in `R04` confirmed the availability of `account_index` and `base_worksheet` before `load_dictionary`, ensuring prerequisites were met.  
- The `publish` action succeeded despite no explicit grouping or mapping steps, suggesting the task’s deliverable was met via the dictionary attachment alone.  

**Applicability:**  
This skill applies to work orders requiring `dictionary_attached` as a required output, where `load_dictionary` is the sole valid tool. Resolved in `R04`; unresolved cases may involve workflows with additional dependencies not tested here.
</trajectory_skill>

<trajectory_skill id="R05">


**Provisional Skill: Reporting-line Assignment via Dictionary and Store Expansion**  
**Applicability**: The trajectory establishes that loading the account dictionary (`load_dictionary`) and expanding the store group (`expand_store`) are prerequisites for assigning reporting lines (`map_lines`) to source accounts. The successful publication (`publish`) confirms that `mapped_rows` (required output) is generated when these steps are executed in sequence.  

**Observed Rules**:  
1. **Dictionary Attachment**: `load_dictionary` must be called first to link accounts to supplier records.  
2. **Store Expansion**: `expand_store` is required to access source rows for mapping.  
3. **Sequential Processing**: `map_lines` depends on both `dictionary_attached` and `store_expanded` being available.  
4. **Publication Condition**: The worksheet meets the deliverable (mapped rows) after `map_lines` is applied, allowing `publish` to succeed.  

**Untested Possibilities**:  
- Alternative sequences (e.g., expanding accounts or periods before store expansion) are not tested here. While `expand_account` or `expand_period` might be theoretically relevant, the trajectory assumes store expansion is sufficient for the task.  
- Unchecked dependencies: Whether `account_index` or `period_expanded` could replace `store_expanded` in this context remains unresolved.  

**Un ruled-out**:  
- The success of `publish` does not preclude other valid paths (e.g., using `aggregate` or `index_accounts` for intermediate steps). However, the task’s deliverable (mapped rows) is explicitly achieved via `map_lines`, making such alternatives unnecessary for this instance.  

**Citation**: Trajectory `R05` (steps 1–4) confirms the skill’s validity. Observations show `dictionary_attached`, `store_expanded`, and `mapped_rows` are present post-processing, aligning with the required output.
</trajectory_skill>

<trajectory_skill id="R07">


**Provisional Skill:**  
The trajectory establishes that loading the dictionary (`load_dictionary`), mapping lines (`map_lines`), and aggregating data (`aggregate`) are sufficient to produce the required output `store_totals` for publication. This sequence of steps meets the deliverable "Deliver one signed total per period, store and reporting line" with minimal calls (4 out of 9 allowed).  

**Observations:**  
- **Confirmed:** `dictionary_attached`, `mapped_rows`, and `store_totals` were successfully generated.  
- **Terminal Outcome:** `publish` was accepted (task success: true), confirming the worksheet met the deliverable.  
- **Resource Efficiency:** 4 calls (minimum required) with 4 work units consumed, aligning with the "fewest calls" constraint.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Expanding account (`expand_account`) or period (`expand_period`) groups could have been alternative paths, but the trajectory did not attempt them. The success of `aggregate` suggests these expansions are not required here.  
- **Ruled Out:** Reusing `store_expanded` or `period_expanded` from the starting stock was unnecessary, as `aggregate` directly produced `store_totals` without needing expanded groups.  

**Alternative Explanations:**  
- The success of `aggregate` might depend on the dictionary being properly loaded (`dictionary_attached`) and lines mapped (`mapped_rows`), which were critical prerequisites.  
- The trajectory’s optimal path (4 calls) could have been validated by other sequences, but no such alternatives were tested.  

**Rules Supported:**  
- `aggregate` produces `store_totals` when `dictionary_attached` and `mapped_rows` are present.  
- `publish` is valid when `store_totals` is generated and the worksheet meets the deliverable.  
- Single-use processing tools (e.g., `load_dictionary`) cannot be reapplied once completed.  

**Unresolved Cases:**  
- Whether `expand_account` or `expand_period` could be substituted for `aggregate` in other scenarios remains untested.  
- The role of `store_expanded` in the starting stock is unclear without further evidence.
</trajectory_skill>

<trajectory_skill id="R09">


**Provisional Skill:**  
The `index_accounts` tool, when applied to the expanded store and period groups (i.e., `store_expanded` and `period_expanded`), produces the required `account_index` output. This is confirmed by the trajectory where `index_accounts` was executed after `expand_store` and `period_expanded` were available, leading to the successful publication of `account_index` (trajectory ID: R09, step 3).  

**Observed Conditions:**  
- The `account_index` is generated directly by `index_accounts` when the worksheet contains `store_expanded` and `period_expanded` (as seen in the available_outputs after step 3).  
- The `publish` action succeeds after `account_index` is created, confirming the deliverable is met.  

**Tested vs. Untested Possibilities:**  
- **Ruled out:** Tools like `load_dictionary` or `map_lines` were not used in this trajectory, and their absence does not imply they are irrelevant. The task could theoretically be completed without them, but this case does not test their necessity.  
- **Untested:** The use of `aggregate` or `expand_account` (not used here) might alternatively generate totals or expand accounts, but the trajectory confirms `index_accounts` is sufficient for this specific deliverable.  

**Alternative Explanations:**  
- The success of `index_accounts` could depend on the presence of `source_rows` (not explicitly confirmed in this trajectory), though the worksheet’s starting stock included `base_worksheet` and `account_expanded`.  
- The `publish` step’s acceptance might rely on the worksheet meeting the target output (`account_index`), which is explicitly validated here.  

**Rules Supported:**  
- `index_accounts` produces `account_index` when `store_expanded` and `period_expanded` are available.  
- `publish` is valid when the required output (`account_index`) is present.  

**Unresolved Cases:**  
- Whether `source_rows` are required for `index_accounts` remains untested in this trajectory.  
- The role of `aggregate` or `expand_account` in this context is not explored.
</trajectory_skill>

<trajectory_skill id="R12">


**Provisional Skill:**  
The `load_dictionary` tool must be applied **after** building the `account_index` to successfully attach the account dictionary, as evidenced by the failure in trajectory R12 when `load_dictionary` was used without prior indexing.  

**Observed Conditions:**  
- The `load_dictionary` action in R12 resulted in a **candidate void** (terminal `task_success`: false), indicating the operation failed.  
- The required output `dictionary_attached` was not achieved, despite the tool’s description of attaching the dictionary.  
- The `account_index` (a prerequisite for proper dictionary mapping) was **not used** in this trajectory, suggesting a missing dependency.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Whether `load_dictionary` can succeed without `account_index` (e.g., if the dictionary is preloaded or the worksheet already contains sufficient metadata).  
- **Ruled-Out:** Using `load_dictionary` without `account_index` (as in R12) **fails** because the tool’s output (`dictionary_attached`) is not validated until indexed, per the `index_accounts` tool’s role in linking accounts to supplier keys.  

**Alternative Explanations:**  
- The failure could stem from an incomplete or incorrect dictionary file, not the tool itself.  
- The `account_expanded` output might have been insufficient for mapping, but this was not tested in R12.  

**Applicability:**  
- **Always:** `load_dictionary` requires `account_index` to produce `dictionary_attached`.  
- **Never:** `load_dictionary` can succeed without `account_index` (as per R12’s failure).  
- **Unresolved:** Whether `account_index` is strictly required or if alternative metadata (e.g., `source_rows`) could suffice.
</trajectory_skill>