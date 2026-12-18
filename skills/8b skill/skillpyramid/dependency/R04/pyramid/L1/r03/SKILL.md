---
name: dependency-r04-r03
description: |
  Expand period group and publish when period_expanded is available
---

### Period Expansion Workflow

**Purpose**  
Use the shared `expand-group` capability to expand the period group and publish when the expanded output is ready.

**When to Use**  
- When the deliverable requires `period_expanded` as the final output.  
- When no additional processing (e.g., mapping or aggregation) is needed beyond group expansion.  

**Inputs / Expected Context**  
- A worksheet with base data and prerequisite outputs (e.g., `dictionary_attached`).  
- The specific group to expand: `period`.  

**Workflow**  
1. [reuse skill: expand-group | when: period expansion required | provides: period_expanded]  
2. Verify `period_expanded` is available in `available_outputs`.  
3. Publish the worksheet if `period_expanded` meets the deliverable criteria.  

**Verification**  
- Confirm `period_expanded` appears in `available_outputs` after step 1.  
- Ensure no additional steps (e.g., `map_lines`, `aggregate`) are required for publication.  

**Constraints / Guardrails**  
- **Group specificity**: Only applicable for `period` group expansion.  
- **Atomic operation**: Cannot combine with other steps in the same workflow.  
- **Prerequisite dependency**: Requires `dictionary_attached` for proper expansion.  
- **Irreversible failure**: Applying to an unexpandable group or missing prerequisites voids the candidate.  

**Output**  
- The `period_expanded` output directly satisfies the deliverable, enabling immediate publication.
