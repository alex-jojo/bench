---
name: dependency-r08-r07
description: |
  Provisional Skill: **Load Dictionary → Map Lines → Aggregate → Publish**
---

### Provisional Skill: **Load Dictionary → Map Lines → Aggregate → Publish**

**Observations Establish:**  
- The deliverable `store_totals` requires **`mapped_rows`** (produced by `map_lines`) as a prerequisite.  
- `map_lines` depends on **`dictionary_attached`** (from `load_dictionary`) to assign reporting lines.  
- Aggregation (`aggregate`) must occur after mapping and expansion steps (e.g., `expand_store`, `expand_period`), as seen in the trajectory.  
- Publication succeeds only when all required outputs (`store_totals`, `mapped_rows`, `dictionary_attached`) are present.  

**Untested Possibility:**  
- Whether `expand_account` or `index_accounts` could be reordered without affecting the outcome (not tested in this trajectory).  

**Evidence Rules Out:**  
- Applying `aggregate` before `map_lines` (trajectory shows `map_lines` is required to generate input for aggregation).  
- Publishing without completing all required outputs (`store_totals`, `mapped_rows`).  

**Limitations:**  
- This sequence worked for this task, but dependencies may vary in other cases (e.g., if `expand_store` were required before `map_lines`).  
- No evidence confirms `load_dictionary` is universally required before `map_lines`—only that it was necessary here.  

**Trajectory ID:** R07.
