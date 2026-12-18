---
name: dependency-r07-r02
description: |
  Provisional Skill: Account Expansion for Required Output
---

### Provisional Skill: Account Expansion for Required Output

**Supported Rule**:  
If the required output is `account_expanded`, expanding the account group directly produces it, enabling publication. This is valid when the worksheet already contains the base batch and dictionary, and no other grouping expansions are needed.  

**Applicability**:  
This rule applies in cases where the target deliverable explicitly requires `account_expanded` and the worksheet includes the prerequisite `base_worksheet` and `dictionary_attached`. The trajectory demonstrates that expanding the account group (step 3) directly satisfies the required output, making further expansions (e.g., `period_expanded`, `store_expanded`) unnecessary for this specific task.  

**Unresolved Cases**:  
- **Untested Possibility**: Expanding additional groups (e.g., period or store) might be required in other workflows if the deliverable depends on aggregated data (e.g., `store_totals`).  
- **Evidence Rules Out**: In this instance, the successful publication occurred without needing `aggregate`, `map_lines`, or other tools, indicating that the required output was achieved independently of these steps.  

**Observations**:  
- Trajectory `R02` confirms that `expand_account` produces `account_expanded` (step 3), which was sufficient for publication (step 4).  
- The terminal outcome (`task_success`: true) validates that the workflow met the deliverable requirements without unnecessary steps.  

**Note**: This skill is context-specific to the "Account handoff" task and does not generalize to all work orders. Alternative paths (e.g., using `map_lines` or `aggregate`) may exist but are not required here.
