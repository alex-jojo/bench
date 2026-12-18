---
name: expand-group
description: |
  Expand a specific group (store, account, or period) to produce the required output, enabling publication without additional steps.
---

### Expand Group
**Purpose**  
Directly expand a single group (store, account, or period) to generate the deliverable output, bypassing intermediate steps like mapping or aggregation.

**When to Use**  
- When the target output is explicitly `store_expanded`, `account_expanded`, or `period_expanded`.  
- When no further processing (e.g., `map_lines`, `aggregate`) is required for the deliverable.  

**Inputs / Expected Context**  
- A worksheet containing the base data and any prerequisite outputs (e.g., `base_worksheet`, `dictionary_attached`).  
- The specific group to expand (`store`, `account`, or `period`).  

**Workflow**  
1. **Apply the `expand_*` tool** (e.g., `expand_store`, `expand_account`, or `expand_period`) to the specified group.  
2. **Verify the output** (e.g., `store_expanded`, `account_expanded`, or `period_expanded`) is available in `available_outputs`.  
3. **Publish** the worksheet immediately if the output meets the deliverable criteria.  

**Verification**  
- Confirm the expanded group output (e.g., `store_expanded`) is present in `available_outputs`.  
- Ensure no additional steps (e.g., `map_lines`, `aggregate`) are required for the deliverable.  

**Constraints / Guardrails**  
- **Single-step requirement**: This operation is atomic and cannot be combined with other steps (e.g., `map_lines`) in the same workflow.  
- **Prerequisite dependency**: The group must be expandable in isolation; nested expansions or additional prerequisites (e.g., `dictionary_attached`) are not required for this operation.  
- **Irreversible failure**: Applying this tool to an unexpandable group or missing prerequisites voids the candidate.  

**Output**  
- The expanded group output (e.g., `store_expanded`, `account_expanded`, or `period_expanded`) directly satisfies the deliverable.

[reuse skill: expand-group | when: expand-group required | provides: group expansion]
