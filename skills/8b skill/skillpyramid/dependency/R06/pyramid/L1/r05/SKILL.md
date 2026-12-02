---
name: dependency-r06-r05
description: |
  Provisional Skill: Mapping Requires Indexing and Expansion with Group Expansion Reuse
---

### Provisional Skill: Mapping Requires Indexing and Expansion

**Supported Rules:**  
To produce `mapped_rows`, the sequence `index_accounts` → [reuse skill: direct-group-expansion | when: expand store | provides: store_expanded] → `map_lines` → `publish` is necessary. This was validated in trajectory **R05**, where these steps led to a successful publication. The `index_accounts` tool creates `account_index`, which is a prerequisite for `map_lines`, while the reuse ensures `store_expanded` is available for mapping.  

**Applicability:**  
This sequence applies when the target output is `mapped_rows` and the starting_stock includes `account_expanded` but not `account_index`. The `index_accounts` step is critical to link source accounts to supplier keys, even if `account_expanded` is present.  

**Unresolved Cases:**  
- **Alternative Path:** If `account_index` is already available (e.g., from prior steps), `index_accounts` might be redundant. However, the evidence in R05 rules out skipping `index_accounts` when `account_expanded` is present, as the trajectory explicitly required it.  
- **Missing Prerequisites:** If `store_expanded` is absent, `map_lines` cannot proceed, but this was not tested in the trajectory.  

**Observations:**  
- **R05** confirms that `index_accounts` and the reuse of `direct-group-expansion` are prerequisites for `map_lines`.  
- The publication was accepted after `map_lines`, validating the sequence.  
- No evidence exists for alternative paths (e.g., skipping `expand_store`), as the trajectory adheres strictly to the sequence.  

**Caveats:**  
This skill is provisional and applies to cases matching R05's conditions. Other configurations (e.g., pre-existing `account_index`) may require adjustments.
