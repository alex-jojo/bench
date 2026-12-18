---
name: dependency-r04-r14
description: |
  Prevent redundant operations by reusing the expand-group skill for group expansion
---

### Provisional Skill: Avoid Redundant Operations on Preexisting Outputs

**Purpose**  
Prevent redundant operations by reusing the `expand-group` skill for group expansion, ensuring atomic workflows without unnecessary steps.

**When to Use**  
- When the target output (e.g., `store_expanded`, `account_expanded`, `period_expanded`) is already present in `available_outputs`.  
- When expanding a group is required but no further processing (e.g., `map_lines`, `aggregate`) is needed.  

**Inputs / Expected Context**  
- A worksheet containing the base data and any prerequisite outputs (e.g., `base_worksheet`, `dictionary_attached`).  
- The specific group to expand (`store`, `account`, or `period`).  

**Workflow**  
1. **Check for preexisting outputs**: Verify if `store_expanded`, `account_expanded`, or `period_expanded` is already in `available_outputs`.  
2. **Reuse `expand-group`**: If the output is missing, apply the `expand-group` skill to expand the required group.  
3. **Publish directly**: If the output meets the deliverable criteria, publish the worksheet immediately.  

**Verification**  
- Confirm the expanded group output (e.g., `store_expanded`) is present in `available_outputs` without redundant operations.  
- Ensure no additional steps (e.g., `map_lines`, `aggregate`) are required for the deliverable.  

**Constraints / Guardrails**  
- **Single-step requirement**: This operation is atomic and cannot be combined with other steps (e.g., `map_lines`) in the same workflow.  
- **Prerequisite dependency**: The group must be expandable in isolation; nested expansions or additional prerequisites (e.g., `dictionary_attached`) are not required for this operation.  
- **Irreversible failure**: Applying this tool to an unexpandable group or missing prerequisites voids the candidate.  

**Output**  
- The expanded group output (e.g., `store_expanded`, `account_expanded`, or `period_expanded`) directly satisfies the deliverable.  

[reuse skill: expand-group | when: group expansion required | provides: expand_store, expand_account, expand_period]
