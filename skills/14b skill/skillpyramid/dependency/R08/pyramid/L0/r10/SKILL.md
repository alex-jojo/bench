---
name: dependency-r08-r10
description: |
  Provisional Skill: *Expand Account and Store, Load Dictionary, Map Lines, Then Publish*
---

### Provisional Skill: *Expand Account and Store, Load Dictionary, Map Lines, Then Publish*

**Supported Rules**  
- **Expand `account` and `store` groups** first to unlock `source_rows` and `account_expanded`, which are prerequisites for mapping.  
- **Load the dictionary** (`load_dictionary`) before mapping to ensure account definitions are attached.  
- **Map lines** (`map_lines`) directly produces the required `mapped_rows` output for this deliverable.  
- **Publish immediately** after `mapped_rows` is available, as no further processing is needed.  

**Applicability**  
This sequence works when the starting stock includes `account_index` and `period_expanded`, and the deliverable is `mapped_rows`. The trajectory confirms that expanding `account` and `store`, followed by `map_lines`, achieves the goal in 5 calls (optimal).  

**Unresolved Cases**  
- No evidence here about dependencies if `account_index` is missing or if the deliverable requires aggregation (`store_totals`).  
- Alternative paths (e.g., reordering expansions or skipping `load_dictionary`) are untested but not ruled out by this case.  

**Cited Evidence**  
- Trajectory **R10** shows `expand_account` → `load_dictionary` → `expand_store` → `map_lines` → `publish` succeeds with `mapped_rows` (step 4 observation).  
- `map_lines` is the only operation producing `mapped_rows` (tool description).  
- No conflicts with starting_stock items (`account_index`, `period_expanded`) in this case.
