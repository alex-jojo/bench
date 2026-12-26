---
name: dependency-r12-r17
description: |
  Provisional Skill: Aggregation Dependency on Mapping
---

### Provisional Skill: Aggregation Dependency on Mapping

**Observations:**  
In trajectory R17, attempting to use the `aggregate` tool before `map_lines` resulted in a voided candidate. The system required `mapped_rows` (produced by `map_lines`) as a prerequisite for aggregation, which was missing when `aggregate` was called. The `inspect` steps confirmed that `source_rows` and `account_index` were present but `mapped_rows` were not.

**Supported Rule:**  
Aggregation (`aggregate`) requires `mapped_rows` as input. This is implied by the tool's dependency chain:  
- `map_lines` → produces `mapped_rows`  
- `aggregate` → consumes `mapped_rows` to produce `store_totals`  

**Applicability:**  
This rule applies when the target deliverable depends on `store_totals` (e.g., reporting-line totals). If `mapped_rows` are absent, `aggregate` must be deferred until after `map_lines` is executed.

**Unresolved Cases:**  
- Whether `load_dictionary` or `index_accounts` indirectly affects `map_lines` prerequisites (not tested here).  
- Whether alternative paths (e.g., reusing `source_rows` without `map_lines`) could satisfy deliverables (not ruled out).  

**Key Evidence:**  
- Trajectory R17: `aggregate` failed when `mapped_rows` were missing (step 4).  
- `map_lines` was never called, leaving `mapped_rows` unproduced.  

**Actionable Insight:**  
To avoid voiding the candidate, ensure `map_lines` is executed before `aggregate` when `store_totals` is required.
