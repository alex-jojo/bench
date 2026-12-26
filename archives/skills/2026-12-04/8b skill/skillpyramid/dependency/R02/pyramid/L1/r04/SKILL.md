---
name: dependency-r02-r04
description: |
  Provisional Skill: Account Index Delivery Workflow with Reuse
---

### Provisional Skill: Account Index Delivery Workflow with Reuse

**Supported Rule**:  
To deliver the account index, directly expand the account group using the reusable `expand-group-to-expanded-output` skill, then publish. This approach leverages a shared atomic operation for group expansion, ensuring consistency across deliverables.

**Applicability**:  
This workflow applies when the target deliverable is `account_expanded` (via group expansion), and the worksheet contains `starting_stock`. It assumes the `expand_account` tool is the sole method to produce the required output, and publication requires no explicit inspection due to the shared skill's validation.

**Observations**:  
- **Step 1** (`expand-group-to-expanded-output`) directly produces `account_expanded`, reducing available outputs to include it.  
- **Step 2** (`publish`) is accepted, completing the task with 2 calls (optimal for this deliverable).  

**Unresolved Cases**:  
- **Generalization**: This sequence assumes `expand_account` is the only valid path for `account_expanded`. Alternative tools or workflows would require separate handling.  

**Citation**:  
Trajectory `R04` (synthetic) demonstrates the workflow, with `expand-group-to-expanded-output` producing `account_expanded` and `publish` confirming delivery. The terminal success validates the reuse pattern in this context.
