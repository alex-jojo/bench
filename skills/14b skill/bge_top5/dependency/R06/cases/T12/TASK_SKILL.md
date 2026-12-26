<trajectory_skill id="R05">


### Provisional Skill: **Index Accounts, Expand Store, Map Lines for Reporting-Line Detail**

**Supported Rules:**  
- To deliver `mapped_rows` (required output), **`index_accounts`** must be performed first to link source accounts to supplier records.  
- **`expand_store`** is necessary to expose `source_rows`, a prerequisite for **`map_lines`** (which produces `mapped_rows`).  
- **`map_lines`** must follow these steps to assign reporting lines to postings.  

**Applicability:**  
- This sequence applies when the worksheet lacks `source_rows` (as in trajectory R05, where `expand_store` was required to unlock them).  
- **`index_accounts`** and **`expand_store`** are critical here, but other expansions (e.g., `expand_account`) may be redundant if their outputs are already in `starting_stock`.  

**Unresolved Cases:**  
- Whether **`index_accounts`** is always required if `account_index` is not in `starting_stock` (trajectory R05 confirms it is).  
- If alternative paths (e.g., reusing existing `source_rows` without `expand_store`) could achieve the same result in other scenarios.  

**Evidence from R05:**  
- **`index_accounts`** → unlocked `account_index` (needed for mapping).  
- **`expand_store`** → exposed `source_rows`, enabling **`map_lines`**.  
- **`map_lines`** → produced `mapped_rows`, satisfying the deliverable.  

**Untested Possibilities:**  
- Could **`map_lines`** succeed without **`index_accounts`** if `account_index` is already present?  
- Might **`expand_period`** or **`expand_account`** ever be required for this task?  

**Note:** A single trajectory cannot confirm universal rules (e.g., "always expand store first"). Alternative explanations (e.g., different expansion orders) remain plausible.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: **Account Mapping Workflow**

**Supported Rules**  
- To produce `mapped_rows` (required for publication), the sequence **load_dictionary → index_accounts → map_lines** is necessary.  
  - *Observations from R06*: `load_dictionary` attaches the account dictionary, enabling `index_accounts` to link source accounts to supplier keys, which `map_lines` uses to assign reporting lines.  
  - *Applicability*: This sequence is required when the worksheet lacks `account_index` and `mapped_rows` initially, as in R06.  

**Untested Possibilities**  
- **Alternative pathways**: Could `expand_account` or `expand_store` precede `load_dictionary`? Unconfirmed—R06 did not test this.  
- **Redundancy**: Is `index_accounts` always needed after `load_dictionary`? R06 assumes yes, but no evidence rules out skipping it if `account_index` already exists.  

**Evidence-Ruled-Out Cases**  
- **Skipping steps**: Attempting `map_lines` without `account_index` (produced by `index_accounts`) would fail, as seen in R06’s initial missing outputs.  
- **Reordering**: Applying `publish` before `map_lines` would fail, as `mapped_rows` is explicitly required for delivery.  

**Reservations**  
- This skill applies only to work orders requiring `mapped_rows` with no pre-existing `account_index`. Other configurations (e.g., preloaded dictionaries) may bypass steps.  
- Trajectory R06 does not test whether `load_dictionary` is strictly necessary if `account_index` already exists.  

**Cited Evidence**  
- Trajectory R06: Steps 1–4 confirm the sequence `load_dictionary` → `index_accounts` → `map_lines` → `publish` succeeds with no voided candidates.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Expand Account, Period, and Store Groups to Reveal Source Rows

**Observations from Trajectory R08:**  
- Expanding `account`, `period`, and `store` groups sequentially (steps 1–3) made `source_rows` available in the worksheet.  
- Publishing succeeded immediately after these expansions (step 4), confirming the deliverable was met.  
- No intermediate mapping or aggregation steps were required, as `source_rows` became available directly after expansions.  

**Supported Rule:**  
Expanding the three outermost groups (`account`, `period`, `store`) in sequence is sufficient to reveal `source_rows` when the deliverable requires original postings with contextual metadata.  

**Applicability:**  
This applies to work orders where `source_rows` is a required output and the initial worksheet lacks it, but the `starting_stock` includes `base_worksheet` and prerequisites like `account_index`/`dictionary_attached`.  

**Unresolved Cases:**  
- **Untested Possibility:** Could expanding a subset of these groups (e.g., `account` and `store` only) also reveal `source_rows`?  
- **Alternative Explanation:** The order of expansions might not matter, or other operations (e.g., `map_lines`) could achieve the same result in different contexts.  

**Evidence-Ruled-Out Cases:**  
- Skipping any of the three expansions (`account`, `period`, `store`) would leave `source_rows` unavailable, as observed in the initial state of the worksheet.  

**Note:** This rule is provisional and derived from a single trajectory. Further testing is needed to confirm if it generalizes across all cases where `source_rows` is a deliverable.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: `map_lines` Dependency Chain for Reporting-line Detail

**Supported Rule**:  
When the required output is `mapped_rows` (as in "Reporting-line detail" work orders), the necessary processing sequence involves:  
1. Expanding the **period** group (`expand_period`) to unlock time-bound data.  
2. Indexing accounts (`index_accounts`) to link source accounts to supplier records (requires `account_expanded` from starting stock).  
3. Expanding the **store** group (`expand_store`) to expose `source_rows` (prerequisite for `map_lines`).  
4. Applying `map_lines` to assign reporting lines to postings.  

**Applicability**:  
- This chain applies when `starting_stock` includes `account_expanded` and `dictionary_attached`, as seen in trajectory **R10**.  
- The order of expansions (`expand_period` before `expand_store`) may be arbitrary but was effective here.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_store` precede `expand_period`? The evidence does not rule this out.  
- **Alternative Explanations**: The success might depend on `account_index` being generated before `map_lines`, but other dependencies (e.g., `period_expanded`) are not strictly tied to `map_lines` itself.  

**Evidence from R10**:  
- `expand_period` and `expand_store` unlocked prerequisites for `index_accounts` and `map_lines`.  
- `index_accounts` relied on `account_expanded` (already in starting stock).  
- `map_lines` required `source_rows` from `expand_store`.  

**Limitations**:  
A single trajectory cannot confirm that this sequence is universally optimal or required. Other configurations (e.g., reordering expansions) may work but were not tested here.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill for Work Order `ledger-r06-training-20`

**Observed Conditions and Supported Rules**  
- **Expanding period and store groups** (`expand_period`, `expand_store`) and **mapping lines** (`map_lines`) are necessary steps to generate `source_rows` and `mapped_rows`, which are prerequisites for the deliverable.  
- **Aggregation** (`aggregate`) produces `store_totals`, which may be required for publication, as it was completed before the failed submission.  
- **Publication fails** if the worksheet does not fully meet the deliverable requirements, even if all steps are technically valid (e.g., `source_rows` were present but publication was rejected).  

**Applicability**  
- The sequence `index_accounts → expand_period → expand_store → map_lines → aggregate → publish` is a plausible path for this work order.  
- However, the failure of the final `publish` step indicates that **additional conditions** (e.g., specific output completeness, resource constraints, or deliverable alignment) may not have been satisfied.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled out**: The presence of `source_rows` alone is insufficient for publication (as seen in trajectory R20).  
- **Untested**: Whether **alternative output combinations** (e.g., skipping aggregation or using different expansion orders) could still meet the deliverable.  

**Unresolved Cases**  
- The exact criteria for publication success are not fully clarified by this trajectory.  
- The role of `dictionary_attached` and `account_index` in the deliverable remains unexplored.  

**Citation**  
Trajectory R20 shows that even with all required outputs (`source_rows`, `mapped_rows`, `store_totals`), publication may fail due to unmet deliverable conditions.
</trajectory_skill>