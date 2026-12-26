---
name: dependency-r06-r08
description: |
  Provisional Skill: Expand Account, Period, and Store Groups to Reveal Source Rows
---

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
