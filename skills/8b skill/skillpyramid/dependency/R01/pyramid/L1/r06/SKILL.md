---
name: dependency-r01-r06
description: |
  Provisional Skill: **Mapped Rows Generation via Indexing and Dictionary Attachment**
---

### Provisional Skill: **Mapped Rows Generation via Indexing and Dictionary Attachment**

**Supported Rules:**  
1. **Dependency Chain for `mapped_rows`:**  
   - [reuse skill: expand-group | when: group expansion required | provides: expanded group]  
   - `index_accounts` (builds `account_index`) and `load_dictionary` (attaches `dictionary_attached`) are prerequisites for `map_lines`, which produces `mapped_rows`.  
   - These steps must precede `publish` to fulfill the target deliverable.  

2. **Optimal Call Sequence:**  
   - When the required output is `mapped_rows`, the minimal call sequence is:  
     `expand-group` → `index_accounts` → `load_dictionary` → `map_lines` → `publish`.  
   - This sequence ensures group expansion precedes indexing and mapping, aligning with shared atomic operations.  

**Applicability:**  
- Valid for work orders requiring `mapped_rows` as the deliverable, provided `source_rows` and `account_expanded` (or similar) are already available in `starting_stock`.  
- Assumes no prior `account_index` or `dictionary_attached` exists, as these are explicitly created in the trajectory.  

**Unresolved Cases:**  
- **Untested Possibility:** If `account_index` or `dictionary_attached` were already present, could `map_lines` be executed earlier?  
- **Evidence Rules Out:** Expansions (e.g., `expand_account`) are unnecessary here, as the trajectory succeeds without them. However, their absence may not generalize to all cases (e.g., if grouping is required for aggregation).  

**Caveat:**  
This skill is derived from a single successful trajectory (R06) and does not account for variations in `starting_stock` or deliverable requirements. Always verify prerequisites before applying.
