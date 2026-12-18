---
name: dependency-r04-r07
description: |
  Provisional Skill: Store Totals Publication Workflow with Group Expansion Reuse
---

### Provisional Skill: Store Totals Publication Workflow with Group Expansion Reuse  
**Purpose**  
Produce and publish store totals by leveraging a reusable group expansion operation to streamline the workflow.

**When to Use**  
- When the target output is `store_totals` and group expansion (e.g., `store_expanded`) is required as a prerequisite.  
- When no further processing (e.g., `map_lines`, `aggregate`) is needed beyond the expanded group.  

**Inputs / Expected Context**  
- A worksheet containing the base data and any prerequisite outputs (e.g., `source_rows`, `dictionary_attached`).  
- The specific group to expand (`store`, `account`, or `period`).  

**Workflow**  
1. **Reuse Group Expansion**:  
   [reuse skill: expand-group | when: expand group needed | provides: expanded group]  
   - Apply the `expand_group` skill to expand the required group (e.g., `store_expanded`).  
   - Verify the expanded group output (e.g., `store_expanded`) is available in `available_outputs`.  

2. **Proceed with Publication**:  
   - If the expanded group meets the deliverable criteria, directly publish the worksheet.  
   - If further processing is required (e.g., `map_lines`, `aggregate`), follow the original dependency chain:  
     `load_dictionary` → `map_lines` → `aggregate` → `publish`.  

**Verification**  
- Confirm the expanded group output (e.g., `store_expanded`) is present in `available_outputs`.  
- Ensure publication occurs only when the deliverable (`store_totals`) is fully satisfied.  

**Constraints / Guardrails**  
- **Single-step reuse**: The `expand-group` skill must be applied first to ensure prerequisites are met.  
- **Irreversible failure**: Applying this tool to an unexpandable group or missing prerequisites voids the candidate.  
- **No duplication**: This workflow assumes `expand-group` is already defined and available in `available_outputs`.  

**Output**  
- The final deliverable `store_totals` or the expanded group output, depending on workflow requirements.
