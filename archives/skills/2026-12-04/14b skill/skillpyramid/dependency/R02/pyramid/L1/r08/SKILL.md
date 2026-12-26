---
name: dependency-r02-r08
description: |
  Provisional Skill: Expand Period, Store, and Account Groups to Enable Source Rows for Publication [reuse skill: index-accounts-map-lines | when: deliverable requires mapped_rows | provides: account index and line mapping]
---

### Provisional Skill: Expand Period, Store, and Account Groups to Enable Source Rows for Publication

**Supported Rules**:  
- **Expanding period, store, and account groups** (via `expand_period`, `expand_store`, `expand_account`) is necessary to unlock `source_rows` for publication.  
- **Publication succeeds** when `source_rows` are available and no further processing is required.  
- **Mapping via reuse** is triggered explicitly when `mapped_rows` is required, delegating to the shared `index-accounts-map-lines` workflow.  

**Applicability**:  
- This sequence applies when the deliverable requires `source_rows` and the worksheet already contains the supplier's batch with `account_index` and `dictionary_attached`.  
- Trajectory **R08** confirms that expanding groups in this order (period → store → account) enables `source_rows` without invoking `map_lines` or `aggregate`.  

**Unresolved Cases**:  
- **Untested possibility**: Could a different expansion order (e.g., account → period → store) also unlock `source_rows`?  
- **Evidence rules out**: The need for `map_lines` or `aggregate` when `source_rows` are already available in the starting stock.  

**Cited Observations**:  
- After `expand_account` in step 3, `source_rows` appeared in `available_outputs`.  
- Publishing in step 4 succeeded immediately, confirming `source_rows` met the deliverable.
