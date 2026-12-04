---
name: dependency-r12-r15
description: |
  Provisional Skill: **Ensure `source_rows` Availability Before Mapping**
---

### Provisional Skill: **Ensure `source_rows` Availability Before Mapping**

**Observations Establish:**  
- The `map_lines` operation failed due to a missing prerequisite (`source_rows`), which was not present in the initial `available_outputs` list.  
- The trajectory confirms that attempting `map_lines` without `source_rows` voids the candidate and ends the order.  

**Evidence Rules Out:**  
- Direct use of `map_lines` without first generating `source_rows` via expansion (e.g., `expand_period`).  

**Untested Possibility:**  
- Whether expanding the `period` group (via `expand_period`) would have generated `source_rows`, enabling subsequent `map_lines` processing.  

**Applicability:**  
- This rule applies when the required output (`mapped_rows`) depends on `source_rows`, which are not present in the starting stock.  

**Unresolved Cases:**  
- Whether `source_rows` can be derived from other operations (e.g., `expand_store` or `expand_account`) if `expand_period` is not used.  

**Cited Trajectory:**  
- **R15**: `map_lines` failed due to missing `source_rows` (observed in step 4).
