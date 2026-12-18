---
name: dependency-r11-r10
description: |
  Provisional Skill: **Mapping Requires Prerequisite Expansions and Indexing** with reuse of direct-group-expansion
---

### Provisional Skill: **Mapping Requires Prerequisite Expansions and Indexing**

**Supported Rules:**  
1. **Order Dependency:** [reuse skill: direct-group-expansion | when: expand store | provides: store_expanded] and [reuse skill: direct-group-expansion | when: expand period | provides: period_expanded] must precede `map_lines` to ensure data structure readiness.  
2. **Indexing Necessity:** `index_accounts` is a mandatory prerequisite for `map_lines` to assign reporting lines.  
3. **Publication Timing:** `publish` can only occur after `mapped_rows` is generated and all required outputs are available.  

**Applicability:**  
This sequence applies when the target deliverable is `mapped_rows`, and the starting_stock includes `base_worksheet`, `account_expanded`, and `dictionary_attached`. It assumes the need to expand store/period groups and build an account index.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_account` be omitted if `account_expanded` is already in starting_stock? The evidence does not rule this out, as the trajectory did not require it.  
- **Alternative Path:** If `period_expanded` is not needed, `expand_period` might be skipped, but this would depend on downstream requirements not observed here.  

**Cited Evidence:**  
Trajectory R10 successfully achieved the target by following `[reuse direct-group-expansion for store] → index_accounts → [reuse direct-group-expansion for period] → map_lines → publish`, with all steps validated as non-voided and publication accepted. This establishes the efficacy of the sequence but does not exclude other valid paths.
