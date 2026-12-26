---
name: dependency-r12-r09
description: |
  Provisional Skill: Account Index Generation via Period Expansion
---

### Provisional Skill: Account Index Generation via Period Expansion

**Supported Rule**:  
To deliver the `account_index`, expand the **period** group first, then apply `index_accounts`, and publish when the output is available. This sequence ensures the prerequisite data layers are unlocked for mapping.

**Applicability**:  
Valid for work orders requiring `account_index` as the deliverable, where the starting stock includes `account_expanded` and `store_expanded` but lacks `period_expanded`. The trajectory confirms that expanding `period_expanded` enables `index_accounts` to generate the required output.

**Unresolved Cases**:  
- **Alternative Prerequisites**: Other expansions (e.g., `account` or `store`) might be required in different configurations, but this trajectory does not test those scenarios.  
- **Order Dependency**: The sequence of expanding `period` before `index_accounts` is critical here; deviations could fail (e.g., skipping `period_expanded` would leave data inaccessible).  

**Evidence**:  
Trajectory `R09` shows that expanding `period_expanded` (step 2) and then `index_accounts` (step 3) produces `account_index` (step 3 observation), which is then published (step 4). The success confirms this path, but does not rule out other valid sequences in different contexts.  

**Caveat**:  
This rule is provisional and applies only to the observed case. Other workflows may require additional expansions or steps.
