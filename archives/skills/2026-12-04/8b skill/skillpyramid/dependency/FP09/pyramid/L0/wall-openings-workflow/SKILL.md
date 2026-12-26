---
name: wall-openings-workflow
description: |
  Generates walls with openings via extrusion, door positioning, and cutting
---

### Skill: Wall Openings Workflow  
**Purpose**  
Produce `walls_with_openings` by sequentially extruding walls, resolving door positions, and cutting openings.  

**When to Use**  
- Required when `walls_with_openings` is the target deliverable.  
- Valid when `wall_network` (from prior wall processing) and `door_positions` (from `resolve_door_positions`) are available.  

**Inputs / Expected Context**  
- `wall_network` (from prior wall processing)  
- `door_positions` (from `resolve_door_positions`)  
- Available work units for three processing steps.  

**Workflow**  
1. **Extrude Walls**: Use `extrude_walls` on `wall_network` to generate `wall_solids`.  
2. **Resolve Door Positions**: Apply `resolve_door_positions` to determine opening locations.  
3. **Cut Openings**: Execute `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.  

**Verification**  
- Confirm `walls_with_openings` appears in `available_outputs` after all steps.  
- Ensure no missing prerequisites (e.g., `wall_solids` before `cut_openings`).  

**Constraints / Guardrails**  
- Requires `wall_network` as a foundational input.  
- Cannot reuse `walls_with_openings` if already produced in the inventory.  
- Work units must cover three processing steps (extrusion, positioning, cutting).  

**Output**  
- `walls_with_openings` as the final deliverable for publication.
