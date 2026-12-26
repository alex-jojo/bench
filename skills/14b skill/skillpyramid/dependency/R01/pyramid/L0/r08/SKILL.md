---
name: dependency-r01-r08
description: |
  Provisional Skill: Expand Account Group to Unlock Source Rows for Publication
---

### Provisional Skill: Expand Account Group to Unlock Source Rows for Publication

**Supported Rules**  
- **Expand `account` group** is required to make `source_rows` available when the deliverable targets original postings with source account data.  
- **Publication succeeds** when `source_rows` are present in `available_outputs` alongside required metadata (period, store, etc.).  

**Applicability**  
- This applies to work orders where the deliverable explicitly requires `source_rows` (e.g., "Deliver one original posting per row...").  
- Trajectory **R08** confirms that `expand_account` unlocks `source_rows` (observed in step 3: `available_outputs` includes `source_rows` post-expansion).  

**Unresolved Cases**  
- **Untested possibility**: Could `source_rows` be accessed without expanding `account` in other configurations? (No evidence here; this trajectory only tested expanding `account`.)  
- **Evidence rules out**: Expanding `period` or `store` alone is insufficient to unlock `source_rows` (observed in steps 1–2: `source_rows` remain missing until `account` is expanded).  

**Alternative Explanations**  
- The `account_index` and `dictionary_attached` (starting_stock) might indirectly enable `source_rows`, but the trajectory explicitly links their availability to `expand_account`.  
- Other expansions (e.g., `period`, `store`) may support ancillary data but are not prerequisites for publication in this case.  

**Cited Observations**  
- Trajectory R08, step 3: `available_outputs` gains `source_rows` after `expand_account`.  
- Terminal success confirms `source_rows` were sufficient for publication.
