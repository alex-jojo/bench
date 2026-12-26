---
name: dependency-r04-r10
description: |
  Provisional Skill: Mapping Requires Preceding Expansions and Dictionary Attachment
---

### Provisional Skill: Mapping Requires Preceding Expansions and Dictionary Attachment

**Supported Rule**:  
To produce `mapped_rows` (the required output for "Reporting-line detail"), the sequence `expand_account → load_dictionary → expand_period → map_lines` is necessary. This ensures prerequisites like `account_expanded`, `dictionary_attached`, and `period_expanded` are available before mapping.  

**Applicability**:  
- **Observations**: In trajectory R10, these steps were executed in order, and `mapped_rows` became available after `map_lines` (step 4). Publication succeeded only after this chain completed.  
- **Dependencies**: `map_lines` requires `source_rows` (untested here but implied by initial missing outputs) and prerequisites like `account_index` (already in starting_stock).  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Whether `expand_store` or `aggregate` could be omitted in similar cases (trajectory R10 did not require `store_totals` or `store_expanded` beyond starting_stock).  
- **Ruled Out**: Aggregation (`aggregate`) is unnecessary here, as the deliverable does not require `store_totals`. Also, reusing `store_expanded` from starting_stock avoids redundant expansion.  

**Alternative Explanations**:  
- If `source_rows` were missing, `expand_period` might fail (untested).  
- The order of `expand_account` and `expand_period` might be flexible if dependencies are met (untested).  

**Cited Evidence**: Trajectory R10 (steps 1–5), where `mapped_rows` was achieved only after preceding expansions and dictionary attachment.
