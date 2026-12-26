---
name: dependency-r03-r16
description: |
  Provisional Skill: **Account Index Prerequisite for Mapping**
---

### Provisional Skill: **Account Index Prerequisite for Mapping**

**Supported Rule**:  
The `map_lines` operation requires the `account_index` to be completed before it can succeed. This is evidenced by the voided candidate in step 4 of trajectory R16, where `map_lines` was attempted without first invoking `index_accounts`. The observation shows `account_index` was missing from available outputs at the time of mapping, leading to irreversible failure.

**Applicability**:  
This rule applies when `map_lines` is used to assign reporting lines to postings. The `account_index` (produced by `index_accounts`) is a prerequisite for mapping, as it links source accounts to supplier records. Without this index, the mapping operation cannot resolve account identifiers, causing the candidate to be voided.

**Unresolved Cases**:  
- Whether `load_dictionary` (which attaches the account dictionary) is also required before `map_lines` remains untested in this trajectory. While the dictionary was attached in step 3, the failure occurred in step 4, suggesting the index, not the dictionary, was the missing prerequisite.  
- Alternative explanations (e.g., missing `source_rows` or insufficient work units) are ruled out by the observation: `source_rows` were available after `expand_period` (step 2), and work units were sufficient (5 remaining at step 4).

**Trajectory Evidence**:  
- **R16**: `map_lines` failed after `load_dictionary` but before `index_accounts`, confirming the index is required.  
- **Observation**: `account_index` was not among available outputs at step 4, while `dictionary_attached` was present.  

**Actionable Insight**:  
Always invoke `index_accounts` before `map_lines` to ensure the account index is available for resolving postings. This avoids voiding the candidate and aligns with the dependency chain:  
`expand_period` → `index_accounts` → `map_lines` → `aggregate` (for `store_totals`).
