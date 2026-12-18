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

<trajectory_skill id="R08">


### Provisional Skill:  
**Expanding store, account, and period groups unlocks source_rows for publication.**  

#### Observations:  
- **Necessary sequence**: Expanding `store_expanded` (step 1), `account_expanded` (step 2), and `period_expanded` (step 3) sequentially enables `source_rows` to appear in `available_outputs` (step 3 observation).  
- **Direct publication**: Once `source_rows` is available, `publish` succeeds without requiring intermediate steps like `map_lines` or `aggregate`.  
- **Resource efficiency**: Achieved the target in 4 calls (minimum total), confirming the sequence is optimal for this instance.  

#### Untested Possibilities:  
- **Alternative paths**: Could `source_rows` be generated without expanding all three groups? The trajectory rules out this possibility, as `source_rows` only appears after all three expansions.  
- **Tool redundancy**: Could `map_lines` or `index_accounts` replace expansions? The trajectory excludes these tools, and their absence does not hinder success, suggesting they are not required here.  

#### Resolved Cases:  
- **No need for aggregation**: `store_totals` is not required, as the deliverable focuses on `source_rows`, not summarized data.  
- **No mapping required**: `mapped_rows` is not generated, implying the task does not necessitate assigning reporting lines.  

#### Applicability:  
This skill applies when the target deliverable is `source_rows` and the starting stock includes `base_worksheet`, `account_index`, and `dictionary_attached`. It assumes the required grouping keys (store, account, period) are explicitly exposed via expansions.  

#### Unresolved Cases:  
- **Generalization**: Does this sequence work for other work orders with similar deliverables? Not confirmed; the trajectory only validates this specific case.  
- **Tool dependencies**: Could missing prerequisites (e.g., `load_dictionary`) affect outcomes? The trajectory includes `dictionary_attached` in starting stock, so this is not a factor here.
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