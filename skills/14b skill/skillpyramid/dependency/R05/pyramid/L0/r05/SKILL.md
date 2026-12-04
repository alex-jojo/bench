---
name: dependency-r05-r05
description: |
  Provisional Skill: Reporting-line Assignment Workflow
---

### Provisional Skill: Reporting-line Assignment Workflow

**Supported Rule**:  
When the required output is `mapped_rows` (assigning reporting lines to postings), the necessary steps are:  
1. **Load the account dictionary** (`load_dictionary`) to enable mapping.  
2. **Expand the store group** (`expand_store`) to expose `source_rows` (prerequisite for `map_lines`).  
3. **Map lines** (`map_lines`) to generate `mapped_rows`.  
4. **Publish** once `mapped_rows` is available.  

**Applicability**:  
This sequence applies when:  
- `source_rows` are not preloaded (requires `expand_store`).  
- The account dictionary is not already attached (requires `load_dictionary`).  
- No aggregation or account indexing is needed (as seen in this trajectory).  

**Unresolved Cases**:  
- **Untested possibilities**: Whether `expand_account` or `index_accounts` could be omitted if their outputs are already present in `starting_stock` (as in this case).  
- **Ruled-out possibilities**: Aggregation (`aggregate`) is unnecessary here, as the deliverable does not require `store_totals`.  

**Evidence**:  
- Trajectory R05 successfully used `load_dictionary` → `expand_store` → `map_lines` → `publish` (4 steps, optimal).  
- `source_rows` were missing initially but became available after `expand_store`.  
- `mapped_rows` was the sole required output, confirmed by `publish` acceptance.  

**Alternative Explanations**:  
- If `source_rows` were preloaded (e.g., via prior `expand_store` in `starting_stock`), `expand_store` could be skipped.  
- If the dictionary were already attached, `load_dictionary` would be redundant.  

**Note**: A single trajectory cannot generalize to all cases (e.g., scenarios requiring `aggregate` or `index_accounts`).
