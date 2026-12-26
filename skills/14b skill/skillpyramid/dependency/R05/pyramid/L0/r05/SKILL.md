---
name: dependency-r05-r05
description: |
  Provisional Skill: `map_lines` Dependency Chain
---

### Provisional Skill: `map_lines` Dependency Chain

**Supported Rule**:  
To produce `mapped_rows` (the required output for "reporting-line detail"), the sequence **load_dictionary → expand_store → map_lines** is necessary.  

**Applicability**:  
- **load_dictionary** attaches the account dictionary, enabling account-to-line mapping.  
- **expand_store** exposes `source_rows`, a prerequisite for `map_lines`.  
- **map_lines** directly generates `mapped_rows`, fulfilling the deliverable.  

**Observations from R05**:  
- `load_dictionary` (step 1) provided `dictionary_attached`, enabling subsequent mapping.  
- `expand_store` (step 2) unlocked `source_rows`, required for `map_lines`.  
- `map_lines` (step 3) produced `mapped_rows`, allowing successful publication.  

**Untested Possibilities**:  
- Could `expand_store` precede `load_dictionary`? The trajectory does not test this.  
- Is `account_index` (already in starting_stock) redundant here? Not ruled out.  

**Unresolved Cases**:  
- No evidence confirms whether `index_accounts` is ever required for `map_lines`.  
- Alternative paths (e.g., reordering expansions) remain unvalidated.  

**Conclusion**:  
This sequence achieves the deliverable with minimal calls, but single-example validation preserves ambiguity.
