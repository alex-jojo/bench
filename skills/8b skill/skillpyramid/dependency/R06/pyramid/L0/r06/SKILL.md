---
name: dependency-r06-r06
description: |
  Skill: Reporting-line Assignment via Dictionary and Indexing
---

### Skill: Reporting-line Assignment via Dictionary and Indexing  
**Supported Rule**: To achieve the target output `mapped_rows` for reporting-line detail, the sequence **`load_dictionary` → `index_accounts` → `map_lines`** is required, followed by `publish`. This sequence ensures prerequisites are met: the dictionary is attached, account indexes are built, and mappings are applied before final submission.  

**Applicability**: Valid when the target deliverable explicitly requires `mapped_rows` and the starting_stock includes `source_rows`, `account_expanded`, `period_expanded`, and `store_expanded`. The workflow assumes no missing prerequisites (e.g., `dictionary_attached` or `account_index` are not already present).  

**Unresolved Cases**:  
- **Alternative Order**: Could `index_accounts` be performed before `load_dictionary`? The evidence rules this out here, as `load_dictionary` was necessary to produce `dictionary_attached`, a prerequisite for `index_accounts` (implicit in the tool dependencies).  
- **Skipped Steps**: If `load_dictionary` is omitted, `index_accounts` would fail (no dictionary to link accounts). Similarly, omitting `index_accounts` would prevent `map_lines` from assigning reporting lines.  

**Citation**: Trajectory `R06` (success) confirms this sequence works. No conflicting trajectories are provided.  

**Caution**: This rule applies to this instance only. Other workflows might vary if starting_stock or tool availability differ.
