---
name: dependency-r01-r10
description: |
  Provisional Skill: Mapping Line Assignment for Reporting
---

### Provisional Skill: Mapping Line Assignment for Reporting

**Supported Rules**  
When the deliverable requires `mapped_rows` (assigning reporting lines to source accounts), the following sequence is effective:  
1. **Expand store groups** (`expand_store`) to access nested store data.  
2. **Attach the account dictionary** (`load_dictionary`) to link accounts to supplier records.  
3. **Expand account groups** (`expand_account`) to expose source rows.  
4. **Map lines** (`map_lines`) to assign reporting lines, producing `mapped_rows`.  
5. **Publish** once `mapped_rows` is available.  

**Applicability**  
This applies when `account_index` and `period_expanded` are already present (as in trajectory R10). Reusing existing outputs minimizes calls.  

**Unresolved Cases**  
- **Untested possibilities**: Could `expand_period` or `aggregate` ever be required for `mapped_rows`? Not ruled out here.  
- **Alternative paths**: Could `map_lines` bypass `expand_account` if `source_rows` are already exposed? Not confirmed by this trajectory.  

**Evidence from R10**  
- `expand_store`, `load_dictionary`, and `expand_account` unlocked prerequisites for `map_lines`.  
- No need for `aggregate` or `expand_period` in this case.  
- Publication succeeded after producing `mapped_rows` with 5 optimal calls.  

**Note**  
This skill is context-specific to `mapped_rows` deliverables and assumes starting stock includes `account_index` and `period_expanded`. Other configurations may require different steps.
