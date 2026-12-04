---
name: dependency-r03-r18
description: |
  Provisional Skill: **Expand Period Group When Required Output Is Period Key Materialization**
---

### Provisional Skill: **Expand Period Group When Required Output Is Period Key Materialization**

**Observations Establish:**  
- The required output `period_expanded` was not achieved in trajectory R18, leading to publication rejection.  
- Expanding `store` and `account` groups (steps 2–3) did not fulfill the task, indicating these actions alone are insufficient for period key materialization.  
- The `expand_period` tool was not invoked, leaving its necessity untested.  

**Untested Possibility:**  
- Applying `expand_period` might be required to materialize the period key, as the task explicitly demands it.  

**Evidence Rules Out:**  
- Completing the task via `expand_store` and `expand_account` alone (as done in R18) is insufficient.  

**Applicability & Alternatives:**  
- This rule applies when the deliverable explicitly requires `period_expanded` and no prior `expand_period` action is recorded.  
- Alternative explanations (e.g., missing prerequisites for `expand_period`, or other untried tool sequences) remain possible but unresolved.  

**Trajectory Reference:**  
- R18: `expand_store` and `expand_account` failed to meet the target; `expand_period` was untested.

## Workflow
1. [reuse skill: index-accounts | when: dictionary_attached is present | provides: account_index]  
2. Apply `expand_store` to open exposed store groups.  
3. Apply `expand_account` to open exposed account groups.  
4. Apply `expand_period` to open exposed period groups and achieve `period_expanded`.
