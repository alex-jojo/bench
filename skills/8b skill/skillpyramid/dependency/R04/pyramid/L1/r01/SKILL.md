---
name: dependency-r04-r01
description: |
  Provisional Skill: Store Expansion Sufficiency using expand-group
---

### Provisional Skill: Store Expansion Sufficiency  
**Purpose**  
Leverage the `expand-group` skill to expand the store group directly, satisfying the deliverable with `store_expanded` output.  

**When to Use**  
- When the target output is explicitly `store_expanded`.  
- When no further processing (e.g., `map_lines`, `aggregate`) is required.  

**Inputs / Expected Context**  
- A worksheet containing the base data and any prerequisite outputs (e.g., `base_worksheet`, `dictionary_attached`).  
- The specific group to expand: `store`.  

**Workflow**  
1. [reuse skill: expand-group | when: store_expanded | provides: group expansion]  
2. Verify `store_expanded` is available in `available_outputs`.  
3. Publish the worksheet immediately if the output meets the deliverable criteria.  

**Verification**  
- Confirm `store_expanded` is present in `available_outputs`.  
- Ensure no additional steps (e.g., `map_lines`, `aggregate`) are required.  

**Constraints / Guardrails**  
- **Single-step requirement**: This operation is atomic and cannot be combined with other steps.  
- **Prerequisite dependency**: The group must be expandable in isolation; nested expansions or additional prerequisites (e.g., `dictionary_attached`) are not required.  
- **Irreversible failure**: Applying this tool to an unexpandable group or missing prerequisites voids the candidate.  

**Output**  
- The `store_expanded` output directly satisfies the deliverable.
