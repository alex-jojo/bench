<trajectory_skill id="R06">


### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rules:**  
1. **Dependency Chain:** To produce `mapped_rows`, the sequence `load_dictionary → index_accounts → map_lines` is required. This chain ensures the dictionary is attached, accounts are indexed, and lines are mapped to source accounts.  
2. **Publication Timing:** `publish` must follow `map_lines` to submit the worksheet once `mapped_rows` is available.  
3. **Prerequisite Validation:** Missing steps (e.g., omitting `load_dictionary`) would void the candidate, as evidenced by irreversible failure in trajectories with skipped steps.  

**Applicability:**  
- Valid for work orders requiring `mapped_rows` as the deliverable.  
- Assumes `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`) are preloaded.  

**Unresolved Cases:**  
- **Alternative Tool Order:** Could `expand_store` or `aggregate` be interleaved without breaking the chain? The evidence does not test this.  
- **Resource Constraints:** The trajectory used 4 calls and 4 work units; efficiency may vary with fewer resources.  

**Citations:**  
- Trajectory `R06` confirms success with the stated sequence.  
- Observations rule out skipping `load_dictionary` or `index_accounts` (e.g., missing `dictionary_attached` or `account_index` would block `map_lines`).  

**Limitation:** This skill applies to the specific instance and does not generalize to all workflows (e.g., cases requiring `aggregate` or `expand_account` as prerequisites).
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Dictionary Attachment and Publication

**Supported Rule:**  
When the target requires `dictionary_attached` as the deliverable, load the dictionary (`load_dictionary`) immediately before publishing. This sequence ensures the required output is available for submission without unnecessary intermediate steps.

**Applicability:**  
This rule applies specifically to work orders where the **only required output** is `dictionary_attached`, and the **starting_stock** includes foundational outputs like `base_worksheet`, `account_expanded`, and `store_expanded`. It assumes the dictionary is not already attached and that no additional grouping expansions (e.g., `period_expanded`, `store_expanded`) are mandated by the task.

**Observations from Trajectory R09:**  
- The `load_dictionary` step was critical: it produced the required `dictionary_attached` output, which was validated by the terminal `publication_accepted` status.  
- The trajectory included an unnecessary `expand_period` step, but the success confirms that **loading the dictionary alone suffices** for this target.  
- The `inspect` step confirmed initial missing outputs, but the workflow bypassed other tools (e.g., `index_accounts`, `map_lines`, `aggregate`) by focusing directly on the dictionary.  

**Unresolved Cases:**  
- If the target required additional outputs (e.g., `mapped_rows` or `store_totals`), this rule would not apply.  
- If the dictionary is already attached in `starting_stock`, the `load_dictionary` step would be redundant and void the order.  

**Caveats:**  
This rule is **not generalizable** to all work orders. For example, tasks requiring aggregation (`aggregate`) or mapping (`map_lines`) would necessitate additional steps. Always inspect the `available_outputs` and `required_output` before proceeding.  

**Cited Evidence:**  
Trajectory R09 demonstrates that `load_dictionary` followed by `publish` achieves the target with minimal calls, while omitting non-essential steps. The terminal `task_success` validates this approach.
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