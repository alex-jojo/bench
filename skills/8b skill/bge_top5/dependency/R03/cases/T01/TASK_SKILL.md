<trajectory_skill id="R04">


### Skill: Account Index Delivery via Direct Mapping  
**Supported Rule**: When the target output is `account_index`, perform `index_accounts` immediately after `inspect` to generate it, then `publish` once confirmed.  
**Applicability**: Valid when `dictionary_attached` and `base_worksheet` are preloaded, and no grouping expansions (`expand_account`, etc.) are required.  
**Observations**:  
- Trajectory R04 shows `index_accounts` produces `account_index` directly without needing intermediate expansions (e.g., `account_expanded`).  
- The `inspect` step before and after `index_accounts` confirms the output’s availability, aligning with the requirement to publish only after validation.  
**Unresolved Cases**:  
- If grouping keys (e.g., store, period) are required, expansions might be necessary, but this trajectory rules out such steps for the account index task.  
- A single success does not confirm `index_accounts` is always sufficient; other workflows might need additional steps.  
**Caveat**: Avoid unnecessary operations like `expand_*` or `map_lines` unless explicitly required by the deliverable.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Sequential Processing for Store Totals  
**Supported Rule**: To deliver `store_totals`, first execute `index_accounts` to create `account_index`, then `map_lines` to produce `mapped_rows`, followed by `aggregate` to generate `store_totals`. Finally, `publish` the worksheet once all required outputs are available.  
**Applicability**: Valid for work orders requiring grouping by period, store, and reporting line, where `starting_stock` includes `source_rows`, `dictionary_attached`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  
**Observations**:  
- **Confirmed**: The trajectory successfully completed the task in 4 steps by adhering to this sequence, with each tool's output (e.g., `account_index`, `mapped_rows`, `store_totals`) being a prerequisite for the next.  
- **Ruled Out**: Attempting to skip `map_lines` (e.g., aggregating before mapping) would fail, as `mapped_rows` is explicitly required for `aggregate` to function.  
- **Unresolved**: Alternative sequences (e.g., expanding groups before indexing) may work in other contexts but are not tested here. This case does not establish a universal ordering rule.  

**Citation**: Trajectory `R07` (synthetic) demonstrates this workflow with `task_success` and `success_and_optimal` status.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill:  
**Rule:** To achieve the required output `mapped_rows`, the following steps must be performed in sequence:  
1. Expand the account group (`expand_account`) to produce `account_expanded`.  
2. Build the account index (`index_accounts`) using `account_expanded` and the attached dictionary (`dictionary_attached`).  
3. Expand the period group (`expand_period`) to produce `period_expanded`.  
4. Map lines (`map_lines`) using `account_index` and `period_expanded` to generate `mapped_rows`.  
5. Publish the worksheet once `mapped_rows` is confirmed.  

**Applicability:** This sequence is valid when `dictionary_attached` is already present in starting_stock (as in this case) and when `store_expanded` is not required (since it was already available).  

**Unresolved Cases:**  
- **Untested Possibility:** If `store_expanded` is not pre-existing, expanding the store group (`expand_store`) might be necessary. However, this trajectory does not test this scenario.  
- **Evidence Rules Out:** Expanding the store group is unnecessary in this instance because `store_expanded` was already in starting_stock.  

**Alternative Explanations:**  
- The order of `expand_account` and `expand_period` might be swapped without affecting the outcome, as independent operations can be reordered.  
- The `load_dictionary` tool was not used here, but its absence is justified since `dictionary_attached` was already in starting_stock.  

**Citation:** Trajectory `R10` demonstrates success with this sequence, confirming the rule’s validity for the recorded conditions.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Prerequisite Dependency for Account Indexing**

**Supported Rule:**  
To successfully generate the `account_index`, the `load_dictionary` tool must be executed **before** `index_accounts`. This ensures the account dictionary is attached, which is a prerequisite for mapping source accounts to supplier record keys.  

**Applicability:**  
This rule applies when the target deliverable requires linking source accounts to supplier records (e.g., the "Account index handoff" work order). It is critical in scenarios where the `index_accounts` tool depends on an attached dictionary for accurate mapping.  

**Unresolved Cases:**  
- **Alternative Prerequisite:** If `source_rows` or `store_expanded` are missing, `index_accounts` may fail regardless of the dictionary. However, this trajectory confirms that the failure here was explicitly tied to the absence of the dictionary, not the availability of `source_rows`.  
- **Tool Order Flexibility:** While the trajectory failed due to missing `load_dictionary`, other sequences (e.g., expanding groups first) might still require the dictionary. This rule does not rule out the necessity of other prerequisites but highlights the criticality of the dictionary.  

**Evidence:**  
- **Trajectory R12** shows `index_accounts` failed with a `candidate_void` after being called before `load_dictionary`.  
- The `load_dictionary` tool produces `dictionary_attached`, which is not listed in the initially missing outputs after step 3, implying it was unexecuted.  
- The failure directly correlates to the absence of the dictionary, as the `source_rows` were available.  

**Testable Possibility:**  
If `load_dictionary` is executed before `index_accounts`, the `account_index` might be generated without voiding the candidate. This remains untested in the provided evidence.  

**Rule Limitation:**  
This rule does not apply to work orders where the dictionary is already attached or where `index_accounts` operates independently of the dictionary.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill:  
**When `index_accounts` is completed and `dictionary_attached` is available, `map_lines` must be used next to produce `mapped_rows`.**  

---

### Observations & Rationale:  
1. **Supported Rule**:  
   - The trajectory shows that after `index_accounts` (step 2) completes successfully, the next logical step would be `map_lines` to assign reporting lines to source accounts. This aligns with the target deliverable (`mapped_rows`).  
   - The `dictionary_attached` (from `starting_stock`) is a prerequisite for `map_lines`, as it links source accounts to reporting lines.  

2. **Ruled Out Possibility**:  
   - Attempting `aggregate` (step 4) failed, voiding the candidate. This confirms that `aggregate` (which produces `store_totals`) is irrelevant to the target output (`mapped_rows`). The failure rules out using `aggregate` in this context.  

3. **Unresolved Case**:  
   - The trajectory does not test whether `map_lines` could be applied after `index_accounts` and `dictionary_attached`. However, the failure of `aggregate` and the requirement for `mapped_rows` strongly suggest that `map_lines` is the correct next step.  

---

### Applicability & Limitations:  
- **Applicable**: Only when the target deliverable is `mapped_rows`, and `index_accounts` and `dictionary_attached` are already available.  
- **Unresolved**: If the target were `store_totals`, `aggregate` might be valid. However, this case explicitly requires `mapped_rows`.  

**Cited Trajectory**: R17 (failed due to incorrect use of `aggregate` instead of `map_lines`).
</trajectory_skill>