---
name: dependency-r01-r17
description: |
  Use `map_lines` for Reporting-Line Assignment with group expansion
---

### Use `map_lines` for Reporting-Line Assignment with Group Expansion

**Purpose**  
Assign reporting lines to source accounts using `map_lines`, with optional group expansion via `expand-group-publish` to ensure prerequisites are met before mapping.

**When to Use**  
Use this skill when the deliverable requires assigning reporting lines to source accounts (`mapped_rows`). It ensures group expansion (period, store, or account) is performed via `expand-group-publish` before applying `map_lines`, avoiding conflicts with premature `aggregate` usage.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch (`base_worksheet`).  
- The starting_stock includes `source_rows` and `account_index`.  
- The group to expand (period, store, or account) must be explicitly specified as a prerequisite for `map_lines`.  

**Workflow**  
1. **Expand Required Group**:  
   [reuse skill: expand-group-publish | when: group expansion needed | provides: expanded group key]  
   Expand the specified group (period, store, or account) using `expand-group-publish` to ensure it is materialized before mapping lines.  

2. **Assign Reporting Lines**:  
   Apply `map_lines` to assign reporting lines to each original posting, producing `mapped_rows` as the deliverable.  

**Verification**  
- Confirm the specified group is expanded (e.g., `period_expanded`, `store_expanded`, or `account_expanded`) in `available_outputs`.  
- Validate that `map_lines` produces `mapped_rows` without triggering premature `aggregate` failures.  

**Constraints / Guardrails**  
- **Group Specificity**: Only `period`, `store`, or `account` groups are supported for expansion.  
- **Prerequisite Check**: Ensure the group is not already expanded in `available_outputs` to avoid redundant operations.  
- **No Redundancy**: This skill must be used only when `map_lines` is the final step, not for additional aggregations or expansions.  

**Output**  
- The expanded group key (e.g., `period_expanded`, `store_expanded`, or `account_expanded`) is available in `available_outputs`.  
- The `mapped_rows` deliverable is produced via `map_lines`, fulfilling the task.
