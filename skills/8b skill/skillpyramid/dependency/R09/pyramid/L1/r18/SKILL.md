---
name: dependency-r09-r18
description: |
  Provisional Skill: **Account Expansion Requirement** using expand-group
---

### Provisional Skill: **Account Expansion Requirement**

**Rule**:  
If the target deliverable requires `account_expanded`, then execute `[reuse skill: expand-group | when: account group expansion | provides: account_expanded]` before publication. This ensures the original source account codes are materialized on the worksheet records.  

**Applicability**:  
Valid when the required output is explicitly `account_expanded` (as in trajectory R18), and the available outputs do not include it. Requires confirmation via `inspect` that the group is not already expanded.  

**Unresolved Cases**:  
- If the group expansion is not required, other operations (e.g., `map_lines`, `aggregate`) may suffice, but this rule applies only to group expansion tasks.  
- A failed `expand_*` tool (e.g., due to missing prerequisites) would void the candidate, but this is handled by the tool's constraints.  

**Cited Evidence**:  
- Trajectory R03 used `expand_account` to produce `account_expanded`, confirming the necessity of this step.  
- The `inspect` step confirmed the absence of `account_expanded` before applying the expansion, validating its necessity.  

**Note**: This skill delegates to `expand-group` for account-specific expansion, ensuring atomic reuse across workflows requiring group expansion.
