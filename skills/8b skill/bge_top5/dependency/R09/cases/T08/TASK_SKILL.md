<trajectory_skill id="R02">


### Provisional Skill: Period Expansion for Target Output

**Supported Rule**:  
If the required output is `period_expanded`, apply the `expand_period` tool directly. This action materializes the period key on the worksheet's records, fulfilling the target deliverable.  

**Applicability**:  
This rule applies when the work order explicitly requires `period_expanded` as the final output and the starting_stock includes the base worksheet and `account_index` (as in the example). It assumes no additional grouping (e.g., store or account) is needed beyond period expansion.  

**Unresolved Cases**:  
- **Alternative Groupings**: Expanding other groups (e.g., `store_expanded`) may be unnecessary here but could be required in other workflows with different deliverables. The evidence does not rule out their use in unrelated tasks.  
- **Order of Operations**: The trajectory included an unused `expand_store` step, but the publication succeeded after `expand_period`. This suggests that intermediate expansions are not mandatory for achieving `period_expanded`, though they might be needed for other outputs.  

**Evidence**:  
- Trajectory **R02** shows that `expand_period` (step 3) directly produced `period_expanded`, enabling successful publication (step 4).  
- The `period_expanded` output was not available initially, confirming that `expand_period` was the missing step.  

**Excluded Possibility**:  
The evidence rules out the necessity of `expand_store` for achieving `period_expanded` in this case. However, it does not invalidate the use of such steps in scenarios requiring multiple groupings.  

**Note**: This rule is provisional and applies only to the specific conditions observed in the trajectory. Generalization requires further validation.
</trajectory_skill>

<trajectory_skill id="R06">


### Skill: Mapping Line Assignment with Index and Dictionary  
**Supported Rule**: To produce `mapped_rows` for reporting-line detail, first execute `index_accounts` and `load_dictionary` to establish the account index and dictionary attachment. Then apply `map_lines` to assign reporting lines, followed by `publish` to submit the deliverable.  

**Applicability**: This sequence is valid when the target output is `mapped_rows`, and the starting_stock includes `source_rows` but lacks `account_index` and `dictionary_attached`. The trajectory confirms that these steps are necessary for the required output under the given conditions.  

**Unresolved Cases**:  
- **Alternative Paths**: If `dictionary_attached` or `account_index` were already present in starting_stock, `load_dictionary` or `index_accounts` might be skipped. However, this trajectory rules out such shortcuts for the recorded conditions.  
- **Untested Possibility**: Could `expand_*` tools (e.g., `expand_store`) be optional here? The trajectory does not test this, as the required output was achieved without them.  

**Observations**:  
- **Confirmed**: `index_accounts` (step 1) and `load_dictionary` (step 2) are prerequisites for `map_lines` (step 3), which generates `mapped_rows`.  
- **Terminal Success**: Publication (step 4) was accepted, validating the sequence.  
- **Evidence Rules Out**: Skipping `index_accounts` or `load_dictionary` would void the candidate, as seen in the irreversible failure semantics.  

**Citation**: Trajectory R06 (ID: R06) demonstrates this rule with a success score of 1.0 and optimal call efficiency.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Sequential Processing for Store Totals

**Supported Rule**:  
When the target deliverable requires `store_totals`, the sequence **`load_dictionary → map_lines → aggregate → publish`** is necessary. This order ensures prerequisites are met:  
1. `load_dictionary` attaches the account dictionary (required for `map_lines`).  
2. `map_lines` generates `mapped_rows` (prerequisite for `aggregate`).  
3. `aggregate` produces `store_totals` (the required output).  
4. `publish` submits the completed worksheet.  

**Applicability**:  
This sequence applies when the starting stock lacks `dictionary_attached`, `mapped_rows`, and `store_totals`, and the deliverable explicitly requires `store_totals`.  

**Unresolved Cases**:  
- If `mapped_rows` or `dictionary_attached` already exist in the starting stock, this sequence may be shortened.  
- Alternative tools (e.g., `expand_*` operations) might be required if grouping keys (period, store) are not pre-expanded.  

**Evidence**:  
Trajectory R07 (success) validates this sequence. Deviating from it (e.g., skipping `load_dictionary`) would violate prerequisites, as seen in the terminal feedback (`necessary_output_process_score`: 1.0 for correct steps).  

**Caveat**:  
This rule is context-specific to the deliverable `store_totals` and the starting stock in this instance. It cannot be generalized as an "always" rule.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill:  
**Sequence of Group Expansions for Source Rows Generation**  
*Rule:* When the target deliverable requires `source_rows` (original postings with period, store, account, and amount), expand the **store**, then **period**, then **account** groups in sequence. This sequence ensures the availability of `source_rows` for publication.  

**Applicability:**  
- Valid in cases where `starting_stock` includes `base_worksheet`, `account_index`, and `dictionary_attached`.  
- Requires that `expand_store`, `expand_period`, and `expand_account` are applied in that order to unlock `source_rows`.  

**Observations from Trajectory R08:**  
1. **Expansion Order Matters:** Expanding `store` (Step 1) → `period` (Step 2) → `account` (Step 3) sequentially added `source_rows` to `available_outputs`, enabling publication.  
2. **No Mapping Needed:** `map_lines` was not used, suggesting `source_rows` were directly accessible via account expansion (possibly via pre-existing `account_index` and `dictionary_attached`).  
3. **Publication Success:** Publishing after the three expansions met the deliverable requirements, validated by `task_success: true` and `publication_accepted`.  

**Unresolved Cases:**  
- **Alternative Tool Use:** Could `map_lines` or `aggregate` have been used instead of expansions? The evidence rules out this possibility here, as `source_rows` were available post-expansion without needing `mapped_rows` or `store_totals`.  
- **Order Variability:** While this sequence worked, other orders (e.g., expanding `account` first) might fail if prerequisites (e.g., `period_expanded`) are missing.  

**Caveats:**  
- This sequence is **not universally applicable** (e.g., if `source_rows` require explicit mapping via `map_lines`).  
- A single success does not guarantee optimality in all contexts (e.g., resource constraints or different starting stocks).  

**Cited Evidence:**  
- Trajectory R08: `expand_store` → `expand_period` → `expand_account` → `publish` achieved `task_success` with minimal calls (4).  
- `source_rows` became available only after `account_expanded` (Step 3).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **"Load Dictionary, Expand Period/Account, Map Lines, and Aggregate for Deliverable"**

#### **Supported Rules**  
1. **Dictionary Attachment**: `load_dictionary` is required to attach the account dictionary, ensuring mapping accuracy.  
   - *Applicability*: Always needed to link source accounts to supplier records.  
   - *Evidence*: Trajectory R20 starts with `load_dictionary`, and its completion is prerequisite for subsequent steps.  

2. **Group Expansion**: Expand `period` and `account` groups to unlock hierarchical data.  
   - *Applicability*: Required to access nested data (e.g., period, store, source account).  
   - *Evidence*: Trajectory R20 uses `expand_period` and `expand_account` to enable mapping.  

3. **Mapping Lines**: `map_lines` assigns reporting lines to original postings, fulfilling the target of "one original posting per row with period, store, source account, and signed amount."  
   - *Applicability*: Necessary to structure raw data into the required format.  
   - *Evidence*: Trajectory R20 invokes `map_lines` after expansion, producing `mapped_rows`.  

4. **Aggregation**: `aggregate` generates totals for grouping keys (e.g., store totals).  
   - *Applicability*: Required if the deliverable includes summarized data.  
   - *Evidence*: Trajectory R20 uses `aggregate` to produce `store_totals`, though publication failed.  

5. **Publication**: `publish` submits the worksheet, but success depends on meeting the exact deliverable.  
   - *Applicability*: Only valid if all required outputs (e.g., `source_rows`, `mapped_rows`) are present.  
   - *Evidence*: Trajectory R20 failed publication, indicating missing or incorrect outputs.  

---

#### **Untested Possibilities**  
- **Alternative Output**: The deliverable might require `mapped_rows` instead of `source_rows`, as `source_rows` was already in starting_stock.  
  - *Evidence*: Trajectory R20 included `source_rows` in starting_stock, but `map_lines` was used, suggesting potential redundancy.  
- **Omission of Aggregation**: If the deliverable does not require totals, `aggregate` might be unnecessary.  
  - *Evidence*: Trajectory R20 included `aggregate`, but publication failed, leaving ambiguity.  

---

#### **Evidence-Ruled Out**  
- **Premature Publication**: Publishing before `map_lines` or `aggregate` would fail, as these steps are prerequisites.  
  - *Evidence*: Trajectory R20 published after `aggregate`, but the task failed, indicating incomplete processing.  
- **Redundant Expansions**: Expanding `store` or other groups is unnecessary if the deliverable does not require store-level data.  
  - *Evidence*: Trajectory R20 expanded `period` and `account`, but not `store`, aligning with the target's focus on period/store.  

---

#### **Unresolved Cases**  
- **Correct Output**: Whether `mapped_rows` or `source_rows` is the required deliverable.  
  - *Observation*: The target specifies "original posting per row with period, store, source account," which aligns with `mapped_rows` (post-mapping).  
- **Publication Conditions**: Why `publish` failed despite `mapped_rows` and `store_totals` being available.  
  - *Observation*: The terminal task_success is false, suggesting missing outputs (e.g., `source_rows` not fully processed).  

---

#### **Applicability Constraints**  
- This skill applies only when the deliverable requires structured data (e.g., `mapped_rows`) and aggregation.  
- It does not apply to deliverables that omit mapping or totals (e.g., raw `source_rows`).  

#### **Citations**  
- Trajectory ID: `R20` (failed publication after `aggregate`).  
- Observations: `mapped_rows`, `store_totals`, and `source_rows` were available, but publication failed.
</trajectory_skill>