<trajectory_skill id="R01">


### Provisional Skill: Direct Period Expansion for Deliverable Submission

**Supported Rule:**  
If the required output is `period_expanded` and the base worksheet is available, expanding the period group directly (`expand_period`) followed by publication (`publish`) satisfies the deliverable without additional steps.  

**Applicability:**  
This rule applies specifically to work orders requiring `period_expanded` as the sole mandatory output, where the base worksheet already contains the necessary data structure. It assumes no dependencies on other outputs like `account_index` or `mapped_rows`.  

**Unresolved Cases:**  
- **Alternative Explanation:** The base worksheet might have implicitly contained period data, making expansion redundant. However, the evidence confirms that `expand_period` was explicitly required to materialize the key.  
- **Untested Possibility:** If multiple grouping expansions (e.g., `store_expanded`) were needed, this rule would not apply. The trajectory does not address such scenarios.  

**Citation:**  
Trajectory `R01` demonstrates that `expand_period` produced `period_expanded`, enabling successful publication with minimal steps. The terminal outcome validates this path, but it cannot generalize to all cases (e.g., orders requiring aggregated outputs like `store_totals`).  

**Constraint:**  
This rule is provisional and does not preclude scenarios requiring intermediate steps (e.g., dictionary loading or mapping). It is valid only for the specific conditions observed in this instance.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Direct Index Generation with Pre-Attached Dictionary

**Supported Rule:**  
If the `dictionary_attached` output is already present and the `base_worksheet` is available, the `index_accounts` tool can be applied directly to produce the required `account_index` output. This eliminates the need for intermediate expansions (e.g., `expand_account`, `expand_period`, etc.) or mapping steps (e.g., `map_lines`) in this specific configuration.

**Applicability:**  
This rule applies **only** when:  
1. The `dictionary_attached` output is in the `starting_stock` (or generated via `load_dictionary`).  
2. The `base_worksheet` is present as the foundational input.  
3. The deliverable explicitly requires the `account_index` output (e.g., "batch index linking source accounts to supplier record keys").  

**Unresolved Cases:**  
- **Alternative Paths:** If the `dictionary_attached` is not pre-attached, `load_dictionary` would be required first, adding an extra step.  
- **Complex Groupings:** If the deliverable required aggregated totals (`store_totals`) or expanded groups (`store_expanded`), additional tools like `aggregate` or `expand_store` would be necessary.  
- **Mapping Dependencies:** If the deliverable required `mapped_rows` (e.g., linking postings to reporting lines), `map_lines` would need to precede `index_accounts`.  

**Evidence-Based Exclusions:**  
- The trajectory **rules out** the need for `expand_*` tools or `map_lines` in this case, as the `account_index` was directly generated without them.  
- The `inspect` step was used twice to confirm the presence of `account_index` before publication, establishing that the output was valid and complete.  

**Caveat:**  
This rule is **not generalizable** to all scenarios. For example, if the `dictionary_attached` were missing or the deliverable required additional processing (e.g., aggregation or expansion), the workflow would differ.  

**Trajectory Reference:**  
- **ID:** R04  
- **Observation:** The `index_accounts` tool produced the required `account_index` output in a single step, validated by the terminal `task_success` and `publication_accepted` status.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill:  
**Sequence of Operations for Generating Mapped Rows**  
To fulfill the deliverable "mapped_rows," the following steps are required in this instance:  
1. **Index Accounts** (`index_accounts`) to produce `account_index`, establishing a link between source accounts and supplier records.  
2. **Expand Store** (`expand_store`) to generate `store_expanded` and unlock `source_rows`, which are prerequisites for mapping.  
3. **Map Lines** (`map_lines`) to assign reporting lines to original postings, producing `mapped_rows`.  
4. **Publish** (`publish`) to submit the worksheet once `mapped_rows` is achieved.  

**Observations Establish:**  
- The sequence `index_accounts → expand_store → map_lines → publish` is optimal and necessary for this instance, as skipping any step (e.g., omitting `expand_store`) would leave missing prerequisites (e.g., `source_rows`).  
- The terminal success (`task_success: true`) confirms that this sequence meets the required output (`mapped_rows`) within the minimum call count (4).  

**Untested Possibility vs. Rules Out:**  
- **Untested:** Alternative sequences (e.g., expanding accounts/periods first) might work in other contexts, but this trajectory rules out such paths for this specific deliverable.  
- **Rules Out:** Skipping `index_accounts` or `expand_store` would fail due to missing prerequisites (e.g., `account_index` or `source_rows`), as evidenced by the irreversible failure consequences in the tool descriptions.  

**Reservations:**  
A single instance cannot confirm this sequence is universally optimal. For example, if `source_rows` were already available, `expand_store` might be unnecessary. However, the evidence here validates the sequence as necessary for the recorded conditions.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Sequential Processing for Store Totals  
**Supported Rules:**  
1. **Index Accounts First:** `index_accounts` must precede `map_lines` to establish the batch index required for mapping.  
2. **Map Lines Before Aggregation:** `map_lines` must occur before `aggregate` to ensure mapped rows are available for grouping.  
3. **Aggregate to Produce Totals:** `aggregate` is necessary to generate `store_totals` from mapped data.  
4. **Publish Final Output:** `publish` is the final step to submit the worksheet when `store_totals` are available.  

**Applicability:**  
This sequence applies when the target deliverable is `store_totals`, and the starting_stock includes `source_rows`, `dictionary_attached`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  

**Unresolved Cases:**  
- **Alternative Orderings:** A different sequence (e.g., `aggregate` before `map_lines`) would fail due to missing prerequisites (e.g., `mapped_rows`).  
- **Missing Prerequisites:** If `account_index` or `mapped_rows` are absent, aggregation cannot proceed.  
- **Resource Constraints:** If work units are insufficient, steps may fail, but this trajectory used 4 calls (optimal).  

**Cited Evidence:**  
Trajectory R07 demonstrates success with this sequence, validating the dependency chain. No conflicting observations exist in this synthetic case.  

**Note:** This skill is provisional and applies only to the recorded conditions. Alternative explanations (e.g., parallel operations) are not tested here.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Group Expansion and Mapping for Source Postings**

**Supported Rules:**  
1. **Expand Account and Store Groups First:**  
   - Expand `account_expanded` and `store_expanded` to unlock access to `source_rows` (initially missing) and ensure grouping keys for aggregation.  
   - **Observation:** In trajectory R20, `source_rows` became available after `expand_store`, indicating that expanding store groups is critical for accessing the required source data.  

2. **Map Lines to Assign Reporting Details:**  
   - Use `map_lines` to link original postings to their period, store, source account, and signed amount.  
   - **Observation:** `mapped_rows` was produced after `map_lines`, aligning with the deliverable requirement to "assign a reporting line to each original posting."  

3. **Avoid Unnecessary Aggregation:**  
   - Aggregation (`store_totals`) is not required if the deliverable only needs individual postings (`source_rows` or `mapped_rows`).  
   - **Observation:** Trajectory R20 included `aggregate` but failed to publish successfully, suggesting that aggregation might have been redundant or misaligned with the target output.  

**Applicability:**  
This skill applies when the deliverable requires individual source postings with detailed metadata (period, store, account, amount) rather than aggregated totals. It assumes the starting stock includes `base_worksheet`, `period_expanded`, and `dictionary_attached`.  

**Unresolved Cases:**  
- **Ambiguity in Aggregation Necessity:** If the deliverable requires both individual postings and totals, `aggregate` may be needed. However, in this case, the publication failure suggests it was unnecessary.  
- **Order of Operations:** While `expand_account` and `expand_store` are critical, the exact sequence (e.g., `expand_account` before `expand_store`) may vary depending on data structure.  

**Citations:**  
- Trajectory R20: `expand_store` unlocked `source_rows`, and `map_lines` produced `mapped_rows` (step 3–4).  
- Terminal feedback: Publication failed despite completing `mapped_rows` and `store_totals`, indicating potential misalignment with the deliverable's requirements.  

**Alternative Explanations:**  
- The publication rejection might stem from missing prerequisites (e.g., unprocessed `account_index` or unexpanded `period_expanded`), though these were already addressed in the trajectory.  
- The target may implicitly require both `mapped_rows` and `store_totals`, necessitating `aggregate` despite the deliverable's phrasing.  

This skill prioritizes direct mapping of source data while avoiding superfluous steps, ensuring minimal calls and alignment with the deliverable's explicit requirements.
</trajectory_skill>