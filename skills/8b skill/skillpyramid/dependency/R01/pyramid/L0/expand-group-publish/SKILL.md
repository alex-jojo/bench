---
name: expand-group-publish
description: |
  Expand a specified group (period, store, or account) and publish the worksheet
---

### Expand Group and Publish

**Purpose**  
Perform the common operation of expanding a specific group (period, store, or account) and publishing the worksheet, which is a reusable atomic step across multiple deliverables.

**When to Use**  
Use this skill when the deliverable requires materializing a group key (e.g., `period_expanded`, `store_expanded`, or `account_expanded`) and finalizing the worksheet via publication. It abstracts the shared sequence of group expansion and submission.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch (`base_worksheet`).  
- The group to expand must be explicitly specified (e.g., `period`, `store`, or `account`).  
- No additional grouping or mapping steps are required for the deliverable.  

**Workflow**  
1. **Expand the group**: Apply the appropriate `expand_*` tool (e.g., `expand_period`, `expand_store`, or `expand_account`) to materialize the group key.  
2. **Publish**: Immediately publish the worksheet once the group expansion is complete, as the deliverable is fulfilled by the expanded group alone.  

**Verification**  
- Confirm the specified group is expanded (e.g., `period_expanded`, `store_expanded`, or `account_expanded`) in `available_outputs`.  
- Validate that publication succeeds with `task_success`: `true` and `publication_accepted`: `true`.  

**Constraints / Guardrails**  
- **Group Specificity**: Only `period`, `store`, or `account` groups are supported. Other group types are invalid.  
- **No Redundancy**: This skill must be used only when the expanded group is the sole required output. Additional steps (e.g., `map_lines`, `aggregate`) are not supported.  
- **Prerequisite Check**: Ensure the group is not already expanded in `available_outputs` to avoid redundant operations.  

**Output**  
- The expanded group key (e.g., `period_expanded`, `store_expanded`, or `account_expanded`) is available in `available_outputs`.  
- The worksheet is published, fulfilling the deliverable.
