---
name: dependency-fp09-r18
description: |
  Sequential Processing for Complete Model Assembly with Wall Openings
---

### Skill: Sequential Processing for Complete Model Assembly with Wall Openings

**Purpose**  
Produce `walls_with_openings` through structured floor/wall construction and opening modifications, leveraging a reusable workflow for door positioning and cutting.

**When to Use**  
- Required when `walls_with_openings` is the target deliverable.  
- Valid when `floor_slabs`, `wall_solids`, and `room_boundaries` are available.  

**Inputs / Expected Context**  
- `room_boundaries` (from prior room tracing)  
- `wall_network` (from wall processing)  
- Available work units for three processing steps.  

**Workflow**  
1. **Build Floor Slabs**: Use `build_floor_slabs` on `room_boundaries` to generate `floor_slabs`.  
2. **Extrude Walls**: Apply `extrude_walls` to `wall_network` to create `wall_solids`.  
3. **Process Wall Openings**: [reuse skill: wall-openings-workflow | when: wall_network and door_positions are available | provides: walls_with_openings]  

**Verification**  
- Confirm `walls_with_openings` appears in `available_outputs` after all steps.  
- Ensure no missing prerequisites (e.g., `wall_solids` before `cut_openings`).  

**Constraints / Guardrails**  
- Requires `room_boundaries` and `wall_network` as foundational inputs.  
- Cannot reuse `walls_with_openings` if already produced in the inventory.  
- Work units must cover three processing steps (floor construction, wall extrusion, opening workflow).  

**Output**  
- `walls_with_openings` as the final deliverable for publication.
