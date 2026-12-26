---
name: dependency-fp09-r04
description: |
  Ensures wall extrusion precedes opening cuts via reusable workflow
---

### Skill: **Extrude Walls Before Cutting Openings**  
**Purpose**  
Guarantee `walls_with_openings` is produced by executing the validated wall-opening workflow with proper prerequisite validation.  

**When to Use**  
- Required when `walls_with_openings` is the target deliverable.  
- Valid when `wall_network` and `door_positions` are available in the inventory.  

**Inputs / Expected Context**  
- `wall_network` (from prior wall processing)  
- `door_positions` (from `resolve_door_positions`)  
- Available work units for the wall-opening workflow.  

**Workflow**  
1. [reuse skill: wall-openings-workflow | when: wall_network and door_positions available | provides: walls_with_openings]  
   - Delegates to the canonical workflow for extrusion, positioning, and cutting.  

**Verification**  
- Confirm `walls_with_openings` appears in `available_outputs` after workflow execution.  
- Validate `wall_network` and `door_positions` are present before workflow initiation.  

**Constraints / Guardrails**  
- Requires `wall_network` as a foundational input.  
- Cannot reuse `walls_with_openings` if already produced in the inventory.  
- Work units must cover the full wall-opening workflow execution.  

**Output**  
- `walls_with_openings` as the final deliverable for publication.
