---
name: dependency-r05-r17
description: |
  Provisional Skill: Mapping Precedence for Reporting-Line Detail
---

### Provisional Skill: Mapping Precedence for Reporting-Line Detail

**Supported Rule**:  
When the required deliverable is `mapped_rows` (assigning reporting lines to source accounts), the `map_lines` tool must be executed **before** any aggregation operations. This ensures the prerequisite `mapped_rows` output is available for downstream processing.

**Applicability**:  
- Observed in trajectory **R17**: The attempt to use `aggregate` (which requires `mapped_rows` as input) failed because `mapped_rows` was never generated. The required output `mapped_rows` was missing despite the availability of `source_rows` and `account_index` (prerequisites for `map_lines`).  
- The `load_dictionary` step (producing `dictionary_attached`) was correctly executed but did not trigger `map_lines`, which was necessary to satisfy the deliverable.

**Unresolved Cases**:  
- Alternative paths involving `expand_account`/`expand_store` were not tested. The trajectory does not confirm whether these expansions are required for `map_lines` or if the existing `account_expanded`/`store_expanded` outputs suffice.  
- The `index_accounts` output was present in starting_stock, but its role in enabling `map_lines` was not validated in this case.

**Evidence-Ruled-Out Possibility**:  
Using `aggregate` directly to fulfill a `mapped_rows` deliverable is invalid. The tool's failure in R17 confirms that `aggregate` (producing `store_totals`) is irrelevant to the target output and cannot substitute for `map_lines`.

**Preserved Alternatives**:  
- The order of `load_dictionary` and `index_accounts` may be flexible if both are prerequisites for `map_lines`.  
- The necessity of expansions (`expand_account`, etc.) remains unproven, as the existing `account_expanded`/`store_expanded` outputs were already present.
