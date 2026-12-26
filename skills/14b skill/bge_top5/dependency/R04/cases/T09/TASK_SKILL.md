<trajectory_skill id="R05">


### Provisional Skill: Map Lines for Reporting-Line Detail

**Supported Rule**:  
When the required output is `mapped_rows` (assigning reporting lines to source accounts), the necessary steps are:  
1. **Load the account dictionary** (if not already attached) to enable accurate mapping.  
2. **Expand the period group** (if not already expanded) to ensure temporal context is available.  
3. **Apply `map_lines`** to assign reporting lines to original postings.  

**Applicability**:  
This rule applies when the work order targets "reporting-line detail" and the starting stock includes `source_rows` (as in trajectory R05). The `map_lines` tool is sufficient to meet the deliverable if prerequisites (dictionary, period expansion) are met.  

**Observations from R05**:  
- `load_dictionary` and `expand_period` were required to prepare for `map_lines`.  
- `map_lines` directly produced the required `mapped_rows`, enabling publication.  
- No need to expand accounts/stores or index accounts, as these were already in starting stock.  

**Unresolved Cases**:  
- **Untested possibility**: If `source_rows` were missing, expanding a store or account group might be necessary.  
- **Evidence rules out**: Aggregation (`aggregate`) or indexing (`index_accounts`) are unnecessary here, as the deliverable does not require store totals or supplier record linkage.  

**Alternative Explanations**:  
- If `dictionary_attached` or `period_expanded` were already present in starting stock, they could be skipped.  
- Other expansions (e.g., `expand_account`) might be required in cases where account-specific mappings are needed, but this was not the case here.  

**Trajectory ID**: R05 (successful, optimal).
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Reporting Line Assignment Workflow

**Supported Rules:**  
- To deliver `mapped_rows` (reporting-line detail), **index_accounts** must first link source accounts to supplier keys, **load_dictionary** must attach the account dictionary, and **map_lines** must assign reporting lines to source postings.  
- **Publish** only after `mapped_rows` is available and all prerequisites are satisfied.  

**Applicability:**  
- This sequence applies when the worksheet includes `source_rows` and requires mapping to reporting lines. The trajectory confirms that `index_accounts`, `load_dictionary`, and `map_lines` are necessary steps here.  

**Unresolved Cases:**  
- Whether `load_dictionary` is always required (e.g., if the dictionary is already attached via `starting_stock`).  
- Whether alternative paths (e.g., skipping expansions) could achieve the same result if `account_expanded`/`period_expanded`/`store_expanded` are not needed.  

**Evidence from Trajectory R06:**  
- Observations confirm that `index_accounts` (step 1), `load_dictionary` (step 2), and `map_lines` (step 3) were required to produce `mapped_rows`, which enabled successful publication (step 4).  
- The evidence **rules out** the need for `aggregate` or expansions (`expand_account`, etc.) in this case, as they were not used.  
- A single example (R06) cannot establish that these steps are universally required, but they are **sufficient for this task**.  

**Alternative Explanations:**  
- If `dictionary_attached` were already present in `starting_stock`, `load_dictionary` might be skipped.  
- If `account_index` were precomputed, `index_accounts` could be omitted. However, the trajectory shows these steps were needed here.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expand All Three Groups to Reveal Source Rows

**Supported Rule**:  
Expanding the `store`, `account`, and `period` groups (via `expand_store`, `expand_account`, `expand_period`) is necessary to make `source_rows` available for publication. In trajectory **R08**, these three expansions were performed sequentially, followed by `publish`, which succeeded because `source_rows` became available after the final expansion of the period group. This suggests that all three expansions are required to unlock the deliverable data.

**Applicability**:  
This rule applies when the target deliverable requires `source_rows` and the initial worksheet lacks them. The expansions likely resolve nested groupings that obscure the source data. The order of expansions in this case (store → account → period) worked, but alternative orders (e.g., period first) may also be valid, as the evidence does not rule them out.

**Unresolved Cases**:  
- **Untested Possibility**: Could fewer than three expansions suffice? (e.g., skipping `expand_account` if the dictionary is already attached).  
- **Evidence-Ruled-Out Case**: Publishing without all three expansions fails, as `source_rows` are not available until the period group is expanded.  

**Observations from R08**:  
- After `expand_store`, `account_expanded` and `store_expanded` were available but not `source_rows`.  
- After `expand_period`, `source_rows` appeared in `available_outputs`, enabling successful publication.  
- No calls to `map_lines` or `aggregate` were needed, as the deliverable did not require transformed or aggregated data.  

**Alternative Explanations**:  
- The `account_index` and `dictionary_attached` in `starting_stock` might have pre-enabled partial expansions, but the trajectory still required all three expansions to unlock `source_rows`.  
- The period expansion may have triggered a cascading reveal of source data tied to time-bound records.  

This skill emphasizes prioritizing group expansions to unlock raw data, reserving mapping/aggregation for deliverables requiring transformed outputs.
</trajectory_skill>

<trajectory_skill id="R09">


### Skill: **Expand Period to Enable Indexing**

**Supported Rule:**  
To generate the `account_index`, first expand the period group to obtain `source_rows`, as this is a prerequisite for `index_accounts`. This step is critical when `source_rows` are not present in the initial worksheet.

**Applicability:**  
- **Observed Case (Trajectory R09):**  
  The `source_rows` were missing initially. Expanding the period group (`expand_period`) added `source_rows`, enabling the `index_accounts` operation to produce the required `account_index`. This sequence was necessary for publication.  

- **Untested Possibility:**  
  If `source_rows` were already available in the worksheet (e.g., via a different expansion or supplier input), `expand_period` might be skipped. However, this trajectory confirms that `expand_period` is required when `source_rows` are absent.  

**Evidence Rules Out:**  
- Direct use of `index_accounts` without first obtaining `source_rows` via `expand_period` (as attempted in this case, but only after `expand_period` was executed).  

**Unresolved Cases:**  
- Whether other expansions (e.g., `expand_account` or `expand_store`) could indirectly provide `source_rows` in different contexts. This trajectory does not test such alternatives.  

**Action Plan:**  
1. Inspect the worksheet to confirm presence of `source_rows`.  
2. If missing, call `expand_period` to unlock `source_rows`.  
3. Apply `index_accounts` to generate `account_index`.  
4. Publish once the required output is present.  

**Note:** A single trajectory cannot confirm universal dependencies, but this pattern holds for cases where `source_rows` are not preloaded.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Identify Minimal Steps to Unlock Required Output**

**Supported Rules:**
- **Expand period groups** (via `expand_period`) is necessary to unlock `source_rows` when it is listed as initially missing but becomes available after this step.  
- **Load_dictionary** is required before any mapping operations to attach the account dictionary to the workbook.  
- **Avoid unnecessary processing**: Mapping (`map_lines`) and aggregation (`aggregate`) are not required if the deliverable is `source_rows` (as confirmed by the initial work order target). These steps replace `source_rows` with `mapped_rows` and `store_totals`, which may invalidate the deliverable.  

**Applicability:**  
- This applies when the target deliverable is `source_rows` and no further transformation (e.g., mapping or aggregation) is specified.  
- Observed in trajectory **R20**: `source_rows` became available after `expand_period` but was overwritten by `map_lines`, leading to a failed publication.  

**Unresolved Cases:**  
- Whether `source_rows` alone satisfies the deliverable without additional processing (e.g., if `source_rows` inherently includes period, store, account, and amount).  
- If the supplier’s batch already contains `source_rows` (as per `starting_stock`), why it was initially missing and required expansion.  

**Citations:**  
- Trajectory **R20** shows `source_rows` appears in `available_outputs` after `expand_period` (step 3), but subsequent `map_lines` (step 4) replaced it, causing the publication to fail.  
- The work order explicitly requests `source_rows` as the deliverable, not `mapped_rows` or `store_totals`.  

**Alternative Explanations:**  
- The `source_rows` might require implicit dependencies (e.g., dictionary attachment or account expansion) to be fully populated, even if it appears in `available_outputs`.  
- The publication failure might stem from missing metadata (e.g., `period_expanded` or `account_expanded`) rather than the presence of `source_rows`.
</trajectory_skill>