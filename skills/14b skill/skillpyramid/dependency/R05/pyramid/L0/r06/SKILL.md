---
name: dependency-r05-r06
description: |
  Provisional Skill: **Index Accounts, Attach Dictionary, Map Lines, Publish**
---

### Provisional Skill: **Index Accounts, Attach Dictionary, Map Lines, Publish**

**Supported Rules**  
- **Required Sequence**: To deliver `mapped_rows` (reporting-line detail), the steps `index_accounts` → `load_dictionary` → `map_lines` → `publish` are necessary and sufficient when starting from `source_rows` and prerequisite outputs (`account_expanded`, etc.).  
- **Prerequisite Dependency**: `map_lines` requires both `account_index` (from `index_accounts`) and `dictionary_attached` (from `load_dictionary`).  
- **Publication Trigger**: `publish` succeeds only when `mapped_rows` is present and all prior steps are completed without voiding the candidate.  

**Applicability**  
- **Trajectory ID**: R06 confirms this sequence with 4 calls (optimal).  
- **Observations**: `index_accounts` and `load_dictionary` enable `map_lines`, which generates the required `mapped_rows`.  

**Unresolved Cases**  
- **Untested Possibilities**:  
  - Could `load_dictionary` be skipped if the workbook already contains the dictionary?  
  - Could `map_lines` be reordered with `aggregate` or expansions?  
- **Ruled Out by Evidence**:  
  - Skipping `index_accounts` or `load_dictionary` would fail `map_lines` (prerequisite missing).  
  - Publishing before `mapped_rows` is generated would fail.  

**Alternative Explanations**  
- The dictionary might not be strictly necessary if `account_index` alone suffices for mapping, but this case depends on the dictionary.  
- Other tool orders (e.g., expanding groups first) might be valid but were not tested here.
