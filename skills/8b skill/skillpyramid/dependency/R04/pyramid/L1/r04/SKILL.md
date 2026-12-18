---
name: dependency-r04-r04
description: |
  Provisional Skill: Dictionary Handoff with Group Expansion
---

### Provisional Skill: Dictionary Handoff with Group Expansion  
**Purpose**  
Load the dictionary and publish when the deliverable is solely the dictionary attachment, with optional group expansion as a prerequisite.  

**When to Use**  
- When the target output is `dictionary_attached` and no further processing (e.g., mapping, aggregation) is required.  
- When group expansion (e.g., `store_expanded`, `account_expanded`, or `period_expanded`) is needed as part of the workflow.  

**Inputs / Expected Context**  
- A worksheet containing the base data and any prerequisite outputs (e.g., `base_worksheet`, `dictionary_attached`).  
- The specific group to expand (`store`, `account`, or `period`) if required.  

**Workflow**  
1. **[reuse skill: expand-group | when: group expansion needed | provides: expanded group output]**  
   - Apply the `expand_*` tool (e.g., `expand_store`, `expand_account`, or `expand_period`) to the specified group.  
2. **Inspect** the worksheet to confirm prerequisites (`base_worksheet`, `dictionary_attached`) are present.  
3. **Load the dictionary** (`load_dictionary`) if the deliverable requires it.  
4. **Publish** the worksheet immediately if the output meets the deliverable criteria.  

**Verification**  
- Confirm the expanded group output (e.g., `store_expanded`) is present in `available_outputs` if required.  
- Ensure no additional steps (e.g., `map_lines`, `aggregate`) are needed for the deliverable.  

**Constraints / Guardrails**  
- **Single-step requirement**: This operation is atomic and cannot be combined with other steps (e.g., `map_lines`) in the same workflow.  
- **Prerequisite dependency**: Group expansion must be explicitly requested; nested expansions or additional prerequisites (e.g., `dictionary_attached`) are not required for this operation.  
- **Irreversible failure**: Applying this tool to an unexpandable group or missing prerequisites voids the candidate.  

**Output**  
- The dictionary attachment (`dictionary_attached`) directly satisfies the deliverable.  
- Expanded group output (e.g., `store_expanded`) is available if group expansion is required.
