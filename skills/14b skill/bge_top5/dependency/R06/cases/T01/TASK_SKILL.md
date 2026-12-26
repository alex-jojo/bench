<trajectory_skill id="R04">


### Provisional Skill: Account Index Handoff

**Supported Rule:**  
When the deliverable requires the `account_index` output, **invoke `index_accounts`** after confirming the account dictionary is attached (via `load_dictionary` or `starting_stock`). This directly produces the required `account_index`, enabling publication without additional steps.

**Applicability:**  
- **Trajectory ID:** R04  
- **Observations:**  
  - `index_accounts` successfully generated `account_index` (required output) in Step 2.  
  - `dictionary_attached` was present in `starting_stock`, satisfying prerequisites.  
  - No expansions (`expand_account`, `expand_period`, etc.) or mapping (`map_lines`) were needed, as they are irrelevant to index generation.  

**Untested Possibility:**  
Whether `load_dictionary` must be explicitly called if `dictionary_attached` is not in `starting_stock` (e.g., if the dictionary is missing initially). This case is not ruled out by the evidence but also not tested here.  

**Unresolved Cases:**  
- Scenarios where the account dictionary is missing and requires `load_dictionary` before `index_accounts`.  
- Whether `inspect` steps are strictly necessary or optional for verifying prerequisites.  

**Alternative Explanations Preserved:**  
The trajectory did not test dependencies between `dictionary_attached` and `index_accounts` beyond confirming their coexistence. Other workflows might require `load_dictionary` explicitly if the dictionary is not pre-attached.
</trajectory_skill>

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

<trajectory_skill id="R07">


### Provisional Skill: Store Close Schedule Processing

**Supported Rule**:  
When the deliverable requires `store_totals` and the starting_stock lacks `account_index` and `mapped_rows`, the sequence **index_accounts → map_lines → aggregate → publish** is a valid path to completion. This was confirmed in trajectory **R07**, where these steps produced the required output with optimal call efficiency (4/4 steps).

**Applicability**:  
- **Prerequisites**: Starting_stock must include `source_rows`, `account_expanded`, `period_expanded`, `store_expanded`, and `dictionary_attached` (as in R07).  
- **Unresolved Cases**: Whether alternative sequences (e.g., reordering expansions or using `inspect` earlier) could achieve the same result with fewer work units.  

**Evidence-Driven Exclusions**:  
- **Ruled Out**: The need for `expand_account`, `expand_period`, or `expand_store` in this case, as their outputs were already in starting_stock.  
- **Untested Possibility**: Whether `load_dictionary` or `inspect` could be omitted if `dictionary_attached` is guaranteed by the supplier.  

**Alternative Explanations**:  
- If `account_index` or `mapped_rows` were pre-existing, skipping `index_accounts` or `map_lines` might be valid. However, this case does not test such scenarios.  

**Trajectory Reference**:  
- **R07** confirmed the sequence, with `aggregate` producing `store_totals` after mapping and indexing.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Index Accounts for Account Index Delivery

**Supported Rule**:  
When the required deliverable is the `account_index` (linking source accounts to supplier record keys), the `index_accounts` tool **must be applied** to generate this output. This is the only tool in the interface that produces `account_index`.

**Applicability**:  
- **Required Output**: `account_index`  
- **Prerequisite**: Availability of `account_expanded` (from starting_stock in this case).  
- **Action**: Call `index_accounts` **before** attempting to publish.  

**Observations from Trajectory R19**:  
- The `account_index` was missing in `available_outputs` at publication attempt.  
- The `index_accounts` tool was never invoked, leading to a rejected publication.  
- The `expand_store` step (producing `source_rows`) is unrelated to generating `account_index`.  

**Untested Possibility**:  
Whether `index_accounts` requires additional prerequisites beyond `account_expanded` (e.g., a dictionary attachment or mapping).  

**Evidence-Ruled-Out Cases**:  
- Using `aggregate`, `map_lines`, or `expand_*` tools to generate `account_index` (none of these produce it).  
- Publishing without `account_index` (explicitly rejected in R19).  

**Alternative Explanations**:  
- The `load_dictionary` tool might be required before `index_accounts`, but this was not tested in R19.  
- The `inspect` step could clarify prerequisites, but the trajectory did not use it for this purpose.  

**Conclusion**:  
To fulfill deliverables requiring `account_index`, prioritize calling `index_accounts` after ensuring `account_expanded` is available. Trajectory R19 confirms that omitting this step results in publication failure.
</trajectory_skill>