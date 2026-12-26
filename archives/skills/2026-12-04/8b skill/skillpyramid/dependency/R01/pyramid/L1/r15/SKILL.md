---
name: dependency-r01-r15
description: |
  Provisional Skill: `map_lines_requires_source_rows` with expanded group prerequisite
---

### Provisional Skill: `map_lines_requires_source_rows` with Expanded Group Prerequisite

**Purpose**  
Perform mapping of lines to reporting rows, ensuring prerequisite group expansion is completed before invoking `map_lines`.

**When to Use**  
Use this skill when the deliverable includes mapped reporting lines (`mapped_rows`) and requires materializing a group (period, store, or account) prior to mapping. It ensures `source_rows` are available by leveraging group expansion.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch (`base_worksheet`).  
- The group to expand must be explicitly specified (e.g., `period`, `store`, or `account`).  
- No additional grouping or mapping steps are required for the deliverable.  

**Workflow**  
1. **Expand the group**:  
   [reuse skill: expand-group-publish | when: group expansion required | provides: expanded group key]  
   - Apply `expand_period`, `expand_store`, or `expand_account` based on the deliverable's group requirement.  
   - Publish the worksheet immediately after expansion to fulfill the deliverable.  

2. **Map lines**:  
   - Invoke `map_lines` to assign reporting lines to original postings.  
   - Ensure `source_rows` are available in `available_outputs` before execution.  

**Verification**  
- Confirm the specified group is expanded (e.g., `period_expanded`, `store_expanded`, or `account_expanded`) in `available_outputs`.  
- Validate that `map_lines` succeeds with `task_success`: `true` and `publication_accepted`: `true`.  

**Constraints / Guardrails**  
- **Group Specificity**: Only `period`, `store`, or `account` groups are supported. Other group types are invalid.  
- **No Redundancy**: This skill must be used only when the expanded group is a prerequisite for mapping. Additional steps (e.g., `aggregate`) are not supported.  
- **Prerequisite Check**: Ensure the group is not already expanded in `available_outputs` to avoid redundant operations.  

**Output**  
- The expanded group key (e.g., `period_expanded`, `store_expanded`, or `account_expanded`) is available in `available_outputs`.  
- The worksheet is published, fulfilling the deliverable.  
- `mapped_rows` are generated via `map_lines` if prerequisites are met.
