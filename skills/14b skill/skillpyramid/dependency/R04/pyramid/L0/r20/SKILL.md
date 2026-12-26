---
name: dependency-r04-r20
description: |
  Provisional Skill: **Identify Minimal Steps to Unlock Required Output**
---

### Provisional Skill: **Identify Minimal Steps to Unlock Required Output**

**Supported Rules:**
- **Expand period groups** (via `expand_period`) is necessary to unlock `source_rows` when it is listed as initially missing but becomes available after this step.  
- **Load_dictionary** is required before any mapping operations to attach the account dictionary to the workbook.  
- **Avoid unnecessary processing**: Mapping (`map_lines`) and aggregation (`aggregate`) are not required if the deliverable is `source_rows` (as confirmed by the initial work order target). These steps replace `source_rows` with `mapped_rows` and `store_totals`, which may invalidate the deliverable.  

**Applicability:**  
- This applies when the target deliverable is `source_rows` and no further transformation (e.g., mapping or aggregation) is specified.  
- Observed in trajectory **R20**: `source_rows` became available after `expand_period` but was overwritten by `map_lines`, leading to a failed publication.  

**Unresolved Cases:**  
- Whether `source_rows` alone satisfies the deliverable without additional processing (e.g., if `source_rows` inherently includes period, store, account, and amount).  
- If the supplier’s batch already contains `source_rows` (as per `starting_stock`), why it was initially missing and required expansion.  

**Citations:**  
- Trajectory **R20** shows `source_rows` appears in `available_outputs` after `expand_period` (step 3), but subsequent `map_lines` (step 4) replaced it, causing the publication to fail.  
- The work order explicitly requests `source_rows` as the deliverable, not `mapped_rows` or `store_totals`.  

**Alternative Explanations:**  
- The `source_rows` might require implicit dependencies (e.g., dictionary attachment or account expansion) to be fully populated, even if it appears in `available_outputs`.  
- The publication failure might stem from missing metadata (e.g., `period_expanded` or `account_expanded`) rather than the presence of `source_rows`.
