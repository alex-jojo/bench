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

<trajectory_skill id="R10">


### Provisional Skill:  
**"To produce `mapped_rows`, expand `account_expanded` and `period_expanded` groups, load the dictionary, and apply `map_lines` after ensuring `source_rows` are accessible."**  

### Observations:  
- **Necessary Steps**: The trajectory demonstrates that `expand_period` (step 1) and `expand_account` (step 3) are required to unlock `source_rows` (step 3 observation). Without these expansions, `source_rows` would not be available for `map_lines` (step 4).  
- **Dependency Chain**: `load_dictionary` (step 2) is critical to link accounts to supplier records, enabling accurate mapping.  
- **Publication Trigger**: `mapped_rows` (produced in step 4) meets the deliverable requirement, allowing `publish` (step 5) to succeed.  

### Distinguished Possibilities:  
- **Unsupported Alternative**: Skipping `expand_period` or `expand_account` would prevent access to `source_rows`, invalidating the mapping step.  
- **Untested Case**: If `source_rows` were already available externally, this sequence might be shortened, but the evidence here rules out such a scenario.  

### Applicability:  
This sequence applies when `source_rows` are not pre-supplied and require group expansions to unlock. It does **not** establish a universal rule, as other workflows might involve different dependencies.  

### Citation:  
Trajectory **R10** confirms this path as optimal (5 calls, 100% efficiency). Alternative steps (e.g., reordering expansions) would fail due to missing prerequisites.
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