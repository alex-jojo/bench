---
name: dependency-r10-r09
description: |
  Provisional Skill: Direct Dictionary Attachment with Group Expansion Reuse
---

### Provisional Skill: Direct Dictionary Attachment with Group Expansion Reuse

**Supported Rule**  
If the required output is `dictionary_attached` and the worksheet already contains the supplier's batch (`base_worksheet`), then **loading the dictionary** (`load_dictionary`) is sufficient to fulfill the deliverable, followed by **publication** (`publish`). This avoids unnecessary expansions (e.g., `expand_account`, `expand_period`, `expand_store`) or mappings (e.g., `map_lines`, `index_accounts`) when the dictionary is already attached.

**Applicability**  
This rule applies to work orders where:  
1. The target explicitly requires `dictionary_attached` as the sole deliverable.  
2. The `base_worksheet` and `starting_stock` include the supplier's batch.  
3. No grouping or mapping operations (e.g., `aggregate`, `map_lines`) are needed for the deliverable.  

**Unresolved Cases**  
- **Untested Possibility**: If the dictionary requires additional validation (e.g., linking to account indices), further steps like `index_accounts` might be necessary.  
- **Ruled Out**: Expansions (e.g., `expand_account`) are unnecessary here, as the trajectory succeeded without them.  

**Observations**  
- Trajectory `R09` achieved success by directly loading the dictionary and publishing, bypassing other tools.  
- The `load_dictionary` step alone completed the required output (`dictionary_attached`), confirming its sufficiency for this case.  

**Caveat**  
This rule is provisional and derived from a single instance. It does not generalize to cases requiring aggregation, mapping, or expanded groups. Always verify prerequisites (e.g., `source_rows`, `account_index`) if additional steps are needed.

[reuse skill: expand-group-and-publish | when: group_expansion_required | provides: group_expansion_and_publication]
