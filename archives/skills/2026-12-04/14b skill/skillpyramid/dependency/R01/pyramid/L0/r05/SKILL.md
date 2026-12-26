---
name: dependency-r01-r05
description: |
  Provisional Skill:
---

### Provisional Skill:  
**When the required output is `mapped_rows` and `account_index` is present, loading the dictionary, expanding the account group, and applying `map_lines` suffices to complete the deliverable.**

#### Observations from Trajectory R05:  
- **Established Conditions**:  
  - The `account_index` was in `starting_stock`, and `source_rows` became available after `expand_account` was applied.  
  - `map_lines` directly produced the required `mapped_rows` output, which triggered a successful publication.  
  - No aggregation or period expansion was needed, as the task required only reporting-line assignment, not grouping or time-based processing.  

- **Untested Possibilities**:  
  - Whether `expand_period` or `aggregate` could be omitted in other cases where `mapped_rows` is the target (e.g., if `source_rows` were already expanded via a different method).  
  - Whether `load_dictionary` is strictly required if the account dictionary is already attached to the workbook.  

- **Evidence-Ruled-Out Cases**:  
  - Applying `aggregate` or `expand_period` before `map_lines` was unnecessary here, as the task did not require period-based grouping or store-level totals.  
  - Reusing `source_rows` without first expanding the account group would fail (as `source_rows` were not in `starting_stock` initially).  

#### Notes:  
This rule applies to tasks where `mapped_rows` is the sole deliverable and `account_index` is preloaded. Alternative paths (e.g., using `load_dictionary` after `expand_account`) remain untested but are not excluded by this evidence.
