---
name: dependency-r09-r10
description: |
  Provisional Skill:
---

### Provisional Skill:  
**When the required output is `mapped_rows` and the starting_stock includes `store_expanded` and `account_index`, perform the sequence: `expand_period` → `load_dictionary` → `expand_account` → `map_lines` → `publish`.**  

#### Observations:  
- **Established Requirements**:  
  - `expand_account` is needed to unlock `source_rows` (prerequisite for `map_lines`).  
  - `load_dictionary` attaches necessary metadata for mapping.  
  - `expand_period` and `expand_account` must precede `map_lines` to ensure all grouping contexts are open.  
  - Publication succeeds only after `mapped_rows` is generated.  

- **Untested Possibilities**:  
  - Whether `expand_store` or `aggregate` could be omitted in similar cases (not required here due to starting_stock).  
  - Alternative orders of `expand_period` and `expand_account` (reordering may not invalidate the workflow).  

- **Evidence-Ruled-Out Cases**:  
  - Aggregation (`aggregate`) is unnecessary when the deliverable is `mapped_rows` (not `store_totals`).  
  - Reusing `source_rows` from prior steps is invalid if they are not explicitly in starting_stock.  

#### Notes:  
This rule applies to trajectories where `source_rows` are not preloaded and `mapped_rows` is the sole deliverable. A single example cannot confirm universal applicability (e.g., cases with missing `account_index` or different deliverables).  
**Trajectory ID**: R10.
