---
name: dependency-r04-r15
description: |
  Provisional Skill: Expand Group Directly for Deliverable
---

### Provisional Skill: Expand Group Directly for Deliverable  
**Purpose**  
Expand a specific group (store, account, or period) directly to satisfy the deliverable, bypassing mapping steps when source rows are unavailable.  

**When to Use**  
- When `source_rows` is missing but a single group expansion (e.g., `store_expanded`, `account_expanded`, or `period_expanded`) suffices for the deliverable.  
- When the workflow must avoid `map_lines` due to missing prerequisites.  

**Inputs / Expected Context**  
- A worksheet containing the base data and any prerequisite outputs (e.g., `base_worksheet`, `dictionary_attached`).  
- The specific group to expand (`store`, `account`, or `period`).  

**Workflow**  
1. **Reuse `expand-group`**: Apply the `expand_*` tool (e.g., `expand_store`, `expand_account`, or `expand_period`) to the specified group.  
2. **Verify expansion**: Confirm the expanded group output (e.g., `store_expanded`) is available in `available_outputs`.  
3. **Publish**: Submit the worksheet immediately if the expanded group meets the deliverable criteria.  

**Verification**  
- Confirm the expanded group output (e.g., `store_expanded`) is present in `available_outputs`.  
- Ensure no further steps (e.g., `map_lines`, `aggregate`) are required for the deliverable.  

**Constraints / Guardrails**  
- **No source rows required**: This workflow bypasses `map_lines` entirely, avoiding failures from missing `source_rows`.  
- **Single-step requirement**: The expansion must be the sole operation; additional steps (e.g., `aggregate`) are not supported.  
- **Irreversible failure**: Applying this tool to an unexpandable group or missing prerequisites voids the candidate.  

**Output**  
- The expanded group output (e.g., `store_expanded`, `account_expanded`, or `period_expanded`) directly satisfies the deliverable.  

[reuse skill: expand-group | when: group expansion required | provides: direct deliverable via expanded group]
