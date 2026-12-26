---
name: dependency-r08-r20
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
If the deliverable requires `source_rows`, avoid applying `map_lines`, as it replaces `source_rows` with `mapped_rows`, rendering the required output unavailable. Instead, after expanding the store (`expand_store`) to generate `source_rows`, proceed directly to `publish`.

**Observations:**  
- In trajectory **R20**, `source_rows` were generated via `expand_store` (step 3) and were available before `map_lines` was applied (step 4).  
- Applying `map_lines` replaced `source_rows` with `mapped_rows`, which may have invalidated the deliverable’s requirement for `source_rows`.  
- The final `publish` attempt failed, suggesting the required output (`source_rows`) was no longer present when publication was triggered.  

**Untested Possibility vs. Evidence-Ruled-Out Case:**  
- **Untested:** Whether `aggregate` or `load_dictionary` affects the availability of `source_rows` (not observed in this case).  
- **Evidence-Ruled-Out:** Using `map_lines` when `source_rows` are explicitly required, as it destroys the required output.  

**Alternative Explanations:**  
- The work order’s `required_output` may have been misconfigured (e.g., intended to require `mapped_rows` instead of `source_rows`). However, this trajectory’s failure aligns with the assumption that `source_rows` must remain intact for publication.  

**Applicability:**  
This rule applies when the deliverable explicitly requires `source_rows` and no downstream processing (e.g., mapping or aggregation) is mandated.
