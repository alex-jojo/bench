---
name: dependency-r04-r20
description: |
  Publish worksheet after expanding period group using reusable expand-group capability.
---

### Publish After Period Expansion
**Purpose**  
Publish the worksheet once the period group has been expanded, leveraging the reusable `expand-group` skill for consistent group expansion logic.

**When to Use**  
- When the deliverable requires `period_expanded` output directly.  
- When no further processing (e.g., `map_lines`, `aggregate`) is needed beyond group expansion.  

**Inputs / Expected Context**  
- A worksheet containing the base data and any prerequisite outputs (e.g., `base_worksheet`, `dictionary_attached`).  
- The specific group to expand (`period`).  

**Workflow**  
1. **[reuse skill: expand-group | when: period group needed | provides: period_expanded]**  
   Apply the `expand-group` skill with the `period` parameter to generate `period_expanded`.  
2. **Verify the output** (`period_expanded`) is available in `available_outputs`.  
3. **Publish** the worksheet immediately if the output meets the deliverable criteria.  

**Verification**  
- Confirm `period_expanded` is present in `available_outputs`.  
- Ensure no additional steps (e.g., `map_lines`, `aggregate`) are required for the deliverable.  

**Constraints / Guardrails**  
- **Single-step requirement**: This operation is atomic and cannot be combined with other steps in the same workflow.  
- **Prerequisite dependency**: The group must be expandable in isolation; nested expansions or additional prerequisites (e.g., `dictionary_attached`) are not required for this operation.  
- **Irreversible failure**: Applying this tool to an unexpandable group or missing prerequisites voids the candidate.  

**Output**  
- The `period_expanded` output directly satisfies the deliverable.
