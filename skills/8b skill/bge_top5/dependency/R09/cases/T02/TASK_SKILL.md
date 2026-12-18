<trajectory_skill id="R04">


### Skill: Dictionary Attachment and Publication  
**Supported Rule**: If the `dictionary_attached` output is achieved via `load_dictionary`, publication can proceed immediately if the required output is the sole deliverable.  
**Applicability**: Valid when the work order’s target explicitly requires only `dictionary_attached` and no further processing (e.g., mapping, aggregation) is needed.  
**Unresolved Cases**:  
- **Untested**: If additional outputs (e.g., `mapped_rows`, `store_totals`) were required, steps like `map_lines` or `aggregate` might be necessary before publication.  
- **Ruled Out**: Expansions (`expand_account`, `expand_period`, etc.) are unnecessary here, as the trajectory succeeded without them.  

**Observations**:  
- Trajectory **R04** confirms that `load_dictionary` (step 2) produces `dictionary_attached`, enabling direct publication (step 4) without intermediate expansions or mappings.  
- The terminal outcome (`task_success`: true) validates that meeting the required output alone satisfies the deliverable.  

**Limitation**: This rule applies only to cases where the target output is singular and does not depend on downstream processing. Multiple outputs or dependencies would require additional steps.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Reporting-Line Assignment via Mapped Rows**

**Supported Rules:**  
1. **Prerequisite Order:** To produce `mapped_rows`, the sequence `load_dictionary → expand_account → map_lines` must be executed before `publish`.  
   - *Applicability:* Valid for work orders requiring `mapped_rows` as the deliverable, where `starting_stock` includes `account_index` and `period_expanded/store_expanded`.  
   - *Observation:* Trajectory R05 successfully achieves `mapped_rows` only after `load_dictionary` (step 1), `expand_account` (step 2), and `map_lines` (step 3).  

2. **Single-Use Constraints:** Once `map_lines` is applied, reusing it or other tools (e.g., `aggregate`) voids the candidate (as seen in the irreversible failure rule).  
   - *Applicability:* Critical for avoiding redundant steps in resource-constrained scenarios (e.g., limited `work_units`).  

**Unresolved Cases:**  
- **Alternative Paths:** Could `expand_period` or `expand_store` replace `expand_account` in some contexts? The evidence rules this out for this instance, as `expand_account` was explicitly required (step 2).  
- **Dictionary Dependency:** If `dictionary_attached` is already present (e.g., from prior steps), `load_dictionary` might be skipped. However, this trajectory assumes it is initially missing.  

**Caveats:**  
- This skill applies to the specific case where `mapped_rows` is the target and `account_index` is part of `starting_stock`.  
- A failed publication (e.g., missing `mapped_rows`) could result from omitting `expand_account` or `map_lines`, as seen in the irreversible failure rule.  

**Cited Evidence:**  
- Trajectory R05 (ID: R05) demonstrates the successful sequence of steps leading to `mapped_rows` and publication.  
- Observations confirm that `load_dictionary` and `expand_account` are prerequisites for `map_lines` in this context.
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

<trajectory_skill id="R13">


### Provisional Skill: **Dictionary Attachment as a Prerequisite for Account Expansion**

**Supported Rules:**  
- **Rule 1:** Expanding an account group (`expand_account`) requires the account dictionary to be attached (`dictionary_attached`) before execution.  
- **Rule 2:** The `expand_account` operation cannot be performed if the dictionary is missing, leading to an irreversible failure (candidate void).  

**Applicability:**  
This rule applies when the target deliverable involves expanding account groups (e.g., `account_expanded`). It is critical in scenarios where the worksheet lacks the `dictionary_attached` output, as observed in trajectory **R13**.  

**Unresolved Cases:**  
- **Alternative Explanation:** The failure in R13 might not solely depend on the missing dictionary. Other prerequisites (e.g., `account_index` or `base_worksheet`) could also influence the outcome, but the evidence does not confirm this.  
- **Untested Possibility:** The dictionary might not always be required for `expand_account`, depending on the data structure or configuration. This remains unverified.  

**Observations:**  
- **Trajectory R13** demonstrates that attempting `expand_account` without `dictionary_attached` results in a void, confirming the necessity of the dictionary in this case.  
- **Evidence Rules Out:** The possibility of successfully expanding accounts without the dictionary in this specific context.  

**Note:** This skill is provisional and applies to the recorded conditions. It does not establish an absolute rule but highlights a critical dependency in the observed scenario.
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