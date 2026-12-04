---
name: dependency-r06-r20
description: |
  Provisional Skill: **Preserve Source Rows for Deliverables Requiring Them**
---

### Provisional Skill: **Preserve Source Rows for Deliverables Requiring Them**

**Observations:**  
- In trajectory R20, `source_rows` became available after the `expand_store` step (step 3).  
- However, the subsequent `map_lines` step (step 4) replaced `source_rows` with `mapped_rows`, making the required deliverable (`source_rows`) unavailable.  
- The failed publication (step 6) occurred despite `source_rows` being present earlier, indicating that processing steps modifying `source_rows` invalidated the deliverable.  

**Supported Rules:**  
1. **Publication Dependency:** If the deliverable explicitly requires `source_rows`, avoid operations that replace them (e.g., `map_lines`) until after publication.  
2. **Timing of Publication:** Publish immediately after `source_rows` becomes available (e.g., after `expand_store`) if no further processing is required.  

**Untested Possibility:**  
- Publishing at step 3 (when `source_rows` were available) might have succeeded, as the deliverable was met.  

**Evidence-Ruled-Out Cases:**  
- Using `map_lines` or `aggregate` before confirming deliverable completeness risks invalidating `source_rows` and causing publication failure.  

**Alternative Explanations:**  
- The deliverable might implicitly require `mapped_rows` or `store_totals`, but the trajectory’s terminal outcome confirms the deliverable explicitly required `source_rows`.  

**Actionable Insight:**  
Always verify the deliverable’s required outputs against the `available_outputs` list before applying irreversible processing steps.
