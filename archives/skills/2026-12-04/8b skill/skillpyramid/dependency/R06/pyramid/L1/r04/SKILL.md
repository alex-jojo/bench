---
name: dependency-r06-r04
description: |
  Provisional Skill: Account Index Delivery via Direct Mapping with Group Expansion
---

### Provisional Skill: Account Index Delivery via Direct Mapping with Group Expansion  
**Supported Rule**: If the required output is `account_index` and the starting_stock includes `base_worksheet` and `dictionary_attached`, then applying [reuse skill: direct-group-expansion | when: account expansion needed | provides: expanded account group], followed by `index_accounts` and `publish` completes the task in three steps.  
**Applicability**: Valid for work orders requiring a direct linkage between source accounts and supplier records, possibly after expanding the account group.  
**Unresolved Cases**:  
- **Untested Possibility**: Could additional tools like `inspect` or `aggregate` be required in alternative workflows?  
- **Evidence Rules Out**: The trajectory confirms that `index_accounts` alone produces the required `account_index`, making further expansions unnecessary.  
**Observations**:  
- Trajectory **R04** shows `index_accounts` generates `account_index` (step 2), enabling immediate publication (step 4) without needing `map_lines` or group expansions.  
- Publication was accepted (`task_success`: true), validating the sequence.  
**Limitation**: This rule applies only to cases where `account_index` is the sole required output and prerequisites (`dictionary_attached`) are pre-satisfied.
