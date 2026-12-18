---
name: dependency-r04-r18
description: |
  Provisional Skill: **Period Expansion Precedes Publication**
---

### Provisional Skill: **Period Expansion Precedes Publication**  
**Purpose**  
Ensure `period_expanded` is generated before publication by delegating to the general `expand-group` skill specialized for period groups.  

**When to Use**  
- When the deliverable requires `period_expanded` as a prerequisite for `publish`.  
- When no additional processing (e.g., `map_lines`, `aggregate`) is needed beyond group expansion.  

**Inputs / Expected Context**  
- A worksheet containing the base data and any prerequisite outputs (e.g., `base_worksheet`, `dictionary_attached`).  
- The specific group to expand: **period**.  

**Workflow**  
1. [reuse skill: expand-group | when: period | provides: group expansion]  
2. Verify `period_expanded` is available in `available_outputs`.  
3. Publish the worksheet if `period_expanded` meets the deliverable criteria.  

**Verification**  
- Confirm `period_expanded` is present in `available_outputs`.  
- Ensure no additional steps (e.g., `map_lines`, `aggregate`) are required for the deliverable.  

**Constraints / Guardrails**  
- **Single-step requirement**: This operation is atomic and cannot be combined with other steps in the same workflow.  
- **Prerequisite dependency**: The group must be expandable in isolation; nested expansions or additional prerequisites (e.g., `dictionary_attached`) are not required for this operation.  
- **Irreversible failure**: Applying this tool to an unexpandable group or missing prerequisites voids the candidate.  

**Output**  
- The `period_expanded` output directly satisfies the deliverable, enabling publication.
