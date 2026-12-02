---
name: sequential-wall-prep-with-door-validation
description: |
  Skill: Sequential Wall Preparation for Openings with Door Position Validation
---

### Skill: Sequential Wall Preparation for Openings with Door Position Validation  
**Purpose**  
Produce `walls_with_openings` through a validated workflow ensuring prerequisite conditions for door position resolution and wall openings.  

**When to Use**  
When preparing walls for openings requires sequential generation of wall solids, validation of prerequisites, and application of door positions.  

**Inputs / Expected Context**  
- `wall_solids` (produced by `extrude_walls`)  
- `assembled_plan` (produced by `stitch_sheets`)  

**Workflow**  
1. Execute `build_wall_footprints` to generate `wall_footprints`.  
2. Run `extrude_walls` to create `wall_solids` from `wall_footprints`.  
3. [reuse skill: validate-door-prerequisites | when: wall_solids and assembled_plan are available | provides: door_positions] to confirm prerequisite states.  
4. Apply `cut_openings` using resolved `door_positions` to produce `walls_with_openings`.  

**Verification**  
Confirm `walls_with_openings` is generated and that the reused validation skill successfully confirmed `wall_solids` and `assembled_plan` availability.  

**Constraints / Guardrails**  
- Fails if `wall_solids` or `assembled_plan` is missing.  
- Cannot execute without prerequisite tools like `build_wall_footprints` or `stitch_sheets`.  

**Output**  
`walls_with_openings` with validated door positions and confirmed prerequisite states.
