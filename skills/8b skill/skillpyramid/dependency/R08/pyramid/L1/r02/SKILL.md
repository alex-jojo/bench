---
name: dependency-r08-r02
description: |
  Provisional Skill: **Account Expansion via Shared Group Materialization**
---

### Provisional Skill: **Account Expansion via Shared Group Materialization**

**Supported Rule**  
[reuse skill: expand-group-to-materialize-key | when: required output is `account_expanded` | provides: account group expansion]  
If the required output is `account_expanded`, invoke the shared group expansion skill with `account` as the target group. Publishing can proceed once `account_expanded` is available, regardless of other expansions performed earlier.

**Applicability**  
This rule applies when the target deliverable explicitly requires `account_expanded` and the starting_stock includes `account_index` (as in the example). It assumes the worksheet already contains the supplier's batch and `base_worksheet`.

**Unresolved Cases**  
- **Order of Expansions:** The trajectory shows `expand_period` was performed before `expand_account`, but the required output was achieved. This suggests that other expansions (e.g., `period_expanded`) may be optional or context-dependent, though their necessity is not ruled out for other workflows.  
- **Missing Prerequisites:** If `account_index` is absent from starting_stock, the shared skill would fail (as it relies on it). However, the example assumes `account_index` is preloaded.

**Observations from Trajectory R02**  
- `inspect` confirmed available outputs (`account_index`, `base_worksheet`).  
- The shared skill produced `account_expanded`, satisfying the required output.  
- `publish` succeeded after `account_expanded` was generated, validating the rule.  

**Alternative Explanations**  
- The `expand_period` step might have been a redundant or context-specific action (e.g., to meet broader reporting requirements).  
- The absence of `map_lines` or `load_dictionary` suggests the deliverable did not require mapping or dictionary attachment, which could vary per task.  

**Caveat**  
This rule is **not generalizable** to all cases. For example, if `account_expanded` depends on additional prerequisites (e.g., `dictionary_attached`), the rule would fail. Always verify available_outputs before invoking the shared skill.
