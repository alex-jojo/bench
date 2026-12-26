---
name: dependency-r06-r17
description: |
  Provisional Skill: Mapping Precedence Over Aggregation
---

### Provisional Skill: Mapping Precedence Over Aggregation

**Supported Rule**:  
To achieve the required output `mapped_rows`, **`map_lines` must be applied to `source_rows`** after completing `index_accounts`. This step is necessary because `map_lines` directly assigns reporting lines to postings, fulfilling the deliverable. 

**Applicability**:  
- **Prerequisite Check**: `index_accounts` (to link accounts) must be completed before `map_lines` (to assign lines).  
- **Observation**: In trajectory **R17**, `index_accounts` was successfully executed, but the subsequent attempt to use `aggregate` failed. This failure confirms that `aggregate` (which produces `store_totals`) requires prerequisites not yet met (e.g., `mapped_rows` or completed expansions).  

**Untested Possibility**:  
Whether `aggregate` could be used *after* `map_lines` to generate `store_totals` as an auxiliary output remains untested in this case.  

**Evidence-Ruled-Out Case**:  
Using `aggregate` before `map_lines` is invalid here, as it caused a `candidate_void`. This aligns with the rule that processing steps must follow dependency chains (e.g., `source_rows` → `map_lines` → `mapped_rows` before aggregation).  

**Unresolved Cases**:  
- Whether `expand_*` operations (e.g., `expand_store`) are required before `map_lines` is not clarified by this trajectory.  
- The role of `dictionary_attached` in enabling `map_lines` is not confirmed.  

**Cited Trajectory**:  
- **R17**: Attempted `aggregate` after `index_accounts` but before `map_lines`, leading to void. `mapped_rows` was never produced.
