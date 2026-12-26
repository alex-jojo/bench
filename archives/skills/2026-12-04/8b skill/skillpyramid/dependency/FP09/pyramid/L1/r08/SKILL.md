---
name: dependency-fp09-r08
description: |
  Completes the floor-plan model by generating walls with openings through a reusable workflow
---

### Skill: Completes the Floor-Plan Model by Generating Walls with Openings  
**Purpose**  
Produce `walls_with_openings` by leveraging a standardized workflow for extrusion, door positioning, and opening cuts.  

**When to Use**  
- Required when `walls_with_openings` is the target deliverable.  
- Valid when `wall_network` and `door_positions` are available as prerequisites.  

**Inputs / Expected Context**  
- `wall_network` (from prior wall processing)  
- `door_positions` (from `resolve_door_positions`)  
- Available work units for the workflow execution.  

**Workflow**  
1. [reuse skill: wall-openings-workflow | when: wall_network and door_positions are available | provides: walls_with_openings]  
   - Delegates to the canonical workflow for extruding walls, resolving door positions, and cutting openings.  

**Verification**  
- Confirm `walls_with_openings` appears in `available_outputs` after workflow execution.  
- Ensure no missing prerequisites (e.g., `wall_network` before workflow initiation).  

**Constraints / Guardrails**  
- Requires `wall_network` as a foundational input.  
- Cannot reuse `walls_with_openings` if already produced in the inventory.  
- Work units must cover the workflow execution.  

**Output**  
- `walls_with_openings` as the final deliverable for publication.
