---
name: dependency-r04-r05
description: |
  Provisional Skill: Mapping for Reporting Lines
---

### Provisional Skill: Mapping for Reporting Lines

**Supported Rule**:  
When the deliverable requires assigning reporting lines to source accounts (`mapped_rows`), **`map_lines`** is a necessary step if `mapped_rows` is missing from the worksheet. This step depends on prerequisites like `dictionary_attached` (from `load_dictionary`) and `period_expanded` (from `expand_period`). Reusing existing outputs in `starting_stock` (e.g., `account_index`, `account_expanded`) avoids redundant processing.

**Applicability**:  
- Observed in trajectory **R05** where `map_lines` completed `mapped_rows` after `load_dictionary` and `expand_period`, enabling successful publication.  
- Confirmed that `map_lines` is required when `mapped_rows` is not in `starting_stock` and the task targets reporting-line detail.  

**Unresolved Cases**:  
- **Untested possibility**: Whether `expand_account` or `expand_store` might also be prerequisites in other configurations (not required here).  
- **Evidence rules out**: The need for `aggregate` or `index_accounts` in this specific task, as the deliverable does not require totals or supplier-record indexing.  

**Alternative Explanations**:  
- If `mapped_rows` were already present in `starting_stock`, `map_lines` would be skipped.  
- Other expansions (e.g., `expand_account`) might be required in tasks involving account-specific groupings, but this case did not necessitate them.  

**Trajectory Evidence**:  
- **R05**: `load_dictionary` → `expand_period` → `map_lines` → `publish` completed the task with 4 optimal calls.  
- `mapped_rows` was the only missing required output, resolved by `map_lines`.

[reuse skill: expand-group-for-output-materialization | when: deliverable explicitly targets period_expanded as output without further processing | provides: period_expanded]
