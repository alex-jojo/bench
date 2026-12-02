---
name: dependency-fp09-r17
description: |
  Skill: Wall Openings Require Extrusion and Door Positioning
---

### Skill: Wall Openings Require Extrusion and Door Positioning  
**Purpose**  
Produce `walls_with_openings` by leveraging the canonical wall openings workflow.  

**When to Use**  
- Required when `walls_with_openings` is the target deliverable.  
- Valid when `wall_network` (from prior wall processing) is available.  

**Inputs / Expected Context**  
- `wall_network` (from prior wall processing)  
- Available work units for the wall openings workflow.  

**Workflow**  
1. **Execute Wall Openings Workflow**:  
   [reuse skill: wall-openings-workflow | when: `wall_network` is available | provides: `walls_with_openings`]  

**Verification**  
- Confirm `walls_with_openings` appears in `available_outputs` after the workflow completes.  
- Ensure no missing prerequisites (e.g., `wall_network` before workflow execution).  

**Constraints / Guardrails**  
- Requires `wall_network` as a foundational input.  
- Cannot reuse `walls_with_openings` if already produced in the inventory.  
- Work units must cover the three processing steps in the wall openings workflow.  

**Output**  
- `walls_with_openings` as the final deliverable for publication.
