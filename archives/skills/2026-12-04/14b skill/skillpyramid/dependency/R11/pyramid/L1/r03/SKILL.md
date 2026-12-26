---
name: dependency-r11-r03
description: |
  Provisional Skill: Period Expansion for Key Materialization with Account Index
---

### Provisional Skill: Period Expansion for Key Materialization with Account Index

**Supported Rule:**  
To materialize the period key on the worksheet (i.e., produce `period_expanded`), the `expand_period` tool must be applied. Observations from trajectory **R03** confirm that after expanding the period group, the required output `period_expanded` became available, enabling successful publication. This workflow assumes the account index is pre-generated as a prerequisite.

**Applicability:**  
This rule applies when the deliverable explicitly requires `period_expanded` as the target output. The trajectory shows that `expand_period` is sufficient to achieve this, though other expansions (e.g., `expand_account`, `expand_store`) were also performed in this instance. The account index is now generated separately as a prerequisite.

**Unresolved Cases:**  
- **Untested Possibility:** Whether `expand_period` alone is sufficient without prior expansions (e.g., `expand_account`, `expand_store`). The evidence here does not confirm or rule out the necessity of these steps, as they may be optional or context-dependent.  
- **Evidence-Ruled-Out Case:** No evidence suggests that `expand_period` fails if applied directly (without prior expansions). The trajectory’s success after all three expansions does not invalidate the possibility of a shorter path.

**Alternative Explanations:**  
The prior expansions (`expand_account`, `expand_store`) might have been performed to satisfy unrelated prerequisites or to unlock nested groups. However, the trajectory’s outcome does not confirm their necessity for the period key materialization. Further testing is required to validate minimal steps.

## Workflow
1. [reuse skill: apply-index-accounts-tool | when: account index required | provides: account_index]
2. Apply `expand_period` tool directly to the worksheet
3. Confirm `period_expanded` appears in available outputs
4. Publish if `period_expanded` satisfies the deliverable
