---
name: dependency-r09-r20
description: |
  Provisional Skill: **Avoid `map_lines` When Deliverable Requires `source_rows`**
---

### Provisional Skill: **Avoid `map_lines` When Deliverable Requires `source_rows`**

**Observations from Trajectory R20:**  
- The required output was `source_rows`, which became available after `expand_account` (Step 3).  
- `map_lines` (Step 4) replaced `source_rows` with `mapped_rows`, rendering the required output unavailable for publication.  
- Despite completing `aggregate` and generating `store_totals`, the failed publication suggests the deliverable required `source_rows` (not `mapped_rows` or `store_totals`).  

**Supported Rule:**  
- If the deliverable requires `source_rows`, **do not** apply `map_lines`, as it irreversibly replaces `source_rows` with `mapped_rows`, violating the publication requirement.  

**Untested Possibility vs. Evidence-Ruled-Out Cases:**  
- **Untested:** Whether `source_rows` could be preserved by reordering operations (e.g., publishing before `map_lines`).  
- **Ruled Out:** `map_lines` is not compatible with deliverables requiring `source_rows` (confirmed by the trajectory’s failed publication after `map_lines`).  

**Alternative Explanations Preserved:**  
- The work order might have required both `source_rows` and `mapped_rows`, but the trajectory’s terminal feedback indicates `source_rows` was the sole target.  
- The `aggregate` step’s output (`store_totals`) may have been irrelevant to the deliverable, but this remains unconfirmed.  

**Applicability:**  
- This rule applies to tasks where `source_rows` is explicitly required and `map_lines` is not part of the processing chain.  
- Reordering steps (e.g., publishing before `map_lines`) is untested but may resolve the issue if the deliverable permits partial outputs.
