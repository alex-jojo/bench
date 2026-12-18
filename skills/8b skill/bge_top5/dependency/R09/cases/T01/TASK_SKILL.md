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

<trajectory_skill id="R09">


### Skill: Account Index Creation via Expansion and Indexing  
**Supported Rule**: To produce the `account_index`, first expand the `account` group using `expand_account`, then apply `index_accounts` on the base worksheet. This sequence ensures the prerequisite data structure (`account_expanded`) is available for indexing.  
**Applicability**: Valid when the target deliverable is `account_index`, and the base worksheet contains the supplier's batch. Requires `expand_account` to be performed before `index_accounts`.  
**Unresolved Cases**:  
- **Untested Possibility**: Could `index_accounts` operate without `account_expanded` in alternative configurations?  
- **Evidence-Ruled Out**: Other expansions (e.g., `period_expanded`, `store_expanded`) are not required here, as the trajectory succeeds without them.  
**Observations**:  
- Trajectory `R09` confirms `expand_account` → `index_accounts` → `publish` achieves the goal in 4 calls.  
- The `account_index` is directly produced by `index_accounts` after expansion, with no need for intermediate aggregation or mapping steps.  
**Note**: This rule is specific to the "Account index handoff" task; other workflows may vary.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Necessity of `expand_account` for `account_expanded` Output**

**Supported Rule**:  
The `account_expanded` output is only achievable by explicitly invoking the `expand_account` tool. This is inferred from the trajectory's failure to meet the required output despite completing unrelated expansions (`store_expanded`, `period_expanded`).

**Applicability**:  
This rule applies to work orders requiring the `account_expanded` output as a deliverable. It is critical to include `expand_account` in the tool sequence when the target output depends on materializing source account codes.

**Observations**:  
- **Trajectory R18** failed to produce `account_expanded` because `expand_account` was omitted from the steps.  
- The `publish` step was rejected due to missing required outputs (`account_expanded`), confirming that `expand_account` is a prerequisite.  
- The `account_expanded` output is not derivable from other tools like `expand_store` or `expand_period`.  

**Untested Possibility**:  
It remains untested whether `expand_account` could be implicitly triggered by other operations (e.g., `map_lines` or `aggregate`). However, the tool descriptions explicitly state that `expand_account` produces `account_expanded`, ruling out indirect derivation.  

**Alternative Explanations**:  
- The `account_expanded` output might depend on additional prerequisites (e.g., `dictionary_attached` or `account_index`), which were already present in the starting stock.  
- The failure in R18 could also stem from resource constraints (e.g., insufficient work units), but the trajectory's `work_units` decreased appropriately after each step, indicating the issue is tool-specific.  

**Reservations**:  
This single example does not establish a universal rule. Other workflows might involve different dependencies, and the `account_expanded` output could theoretically be achieved through alternative means not explored here.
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