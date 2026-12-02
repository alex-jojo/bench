---
name: dependency-r01-r03
description: |
  Provisional Skill: **Account Expansion for Required Output**
---

### Provisional Skill: **Account Expansion for Required Output**

**Purpose**  
Delegate account group expansion and publication to a reusable atomic skill, ensuring consistency with shared group expansion workflows.

**When to Use**  
Use this skill when the deliverable explicitly requires `account_expanded` as the sole output, with no dependencies on other group expansions (e.g., `period_expanded` or `store_expanded`).  

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch (`base_worksheet`).  
- The group to expand is explicitly `account`.  
- No additional grouping or mapping steps are required for the deliverable.  

**Workflow**  
1. **Reuse Shared Operation**:  
   [reuse skill: expand-group-publish | when: account expansion required | provides: account_expanded]  
   This delegates to the shared skill for group expansion and publication, ensuring atomic consistency.  

**Verification**  
- Confirm `account_expanded` is available in `available_outputs`.  
- Validate publication success with `task_success`: `true` and `publication_accepted`: `true`.  

**Constraints / Guardrails**  
- **Group Specificity**: Only `account` group is supported. Other groups are invalid.  
- **No Redundancy**: This skill must be used only when `account_expanded` is the sole required output.  
- **Prerequisite Check**: Ensure the group is not already expanded in `available_outputs` to avoid redundant operations.  

**Output**  
- The `account_expanded` group key is available in `available_outputs`.  
- The worksheet is published, fulfilling the deliverable.
