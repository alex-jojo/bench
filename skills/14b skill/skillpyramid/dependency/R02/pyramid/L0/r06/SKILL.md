---
name: dependency-r02-r06
description: |
  Provisional Skill: *Mapping Lines for Reporting-Line Detail*
---

### Provisional Skill: *Mapping Lines for Reporting-Line Detail*

**Observed Conditions (R06):**  
- The required output `mapped_rows` was achieved by applying `map_lines` after prerequisites `dictionary_attached` (from `load_dictionary`) and `account_index` (from `index_accounts`) were completed.  
- The trajectory confirms that these three steps (load dictionary → index accounts → map lines) are **sufficient** to meet the deliverable "Reporting-line detail" when starting stock includes `source_rows` and expanded groups (`account_expanded`, etc.).  

**Evidence Rules Out:**  
- **Redundant processing**: Reapplying `load_dictionary`, `index_accounts`, or `map_lines` after their outputs exist would void the candidate (as per "single-use processing" rules).  
- **Unnecessary aggregation**: The `aggregate` tool was not required here, as the deliverable did not demand `store_totals`.  

**Untested Possibilities:**  
- Whether `map_lines` is **always** required if `mapped_rows` is missing (e.g., if `source_rows` were already mapped in starting stock).  
- Whether alternative orders (e.g., `index_accounts` before `load_dictionary`) could achieve the same result (though this trajectory’s success suggests dependency on `dictionary_attached` first).  

**Applicability:**  
This skill applies to work orders targeting `mapped_rows` with missing prerequisites. It assumes starting stock includes `source_rows` and expanded groups.  

**Unresolved Cases:**  
- Scenarios where `mapped_rows` is already present in starting stock (no need for `map_lines`).  
- Cases requiring `aggregate` for deliverables involving `store_totals`.  

**Cited Trajectory:** R06 (steps 1–4).
