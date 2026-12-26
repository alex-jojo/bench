---
name: dependency-r09-r03
description: |
  Expand Account for Required Output using shared expand-group
---

### Skill: Expand Account for Required Output  
**Rule**: [reuse skill: expand-group | when: required output is account_expanded | provides: account_expanded]  
**Applicability**: Valid when the worksheet lacks `account_expanded` and the task necessitates materializing source account codes. Requires confirmation via `inspect` that the group is not already expanded.  

**Observations**:  
- Trajectory R03 confirms `expand_account` produces `account_expanded` (step 3), which was critical for meeting the deliverable.  
- The tool’s output (`account_expanded`) aligns with the work order’s explicit requirement.  
- No other tool in the interface generates `account_expanded`, ruling out alternative paths.  

**Unresolved Cases**:  
- If `account_expanded` were not required, other expansions (e.g., `store_expanded`) might suffice, but this case is irrelevant here.  
- A failed `expand_account` (e.g., due to missing prerequisites) would void the candidate, but this was not observed.  

**Caveat**: This rule applies specifically to the "Account handoff" task. Other workflows may require different steps.
