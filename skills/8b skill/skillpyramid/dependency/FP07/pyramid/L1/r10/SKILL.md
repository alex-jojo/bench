---
name: dependency-fp07-r10
description: |
  Sequential processing for complete model assembly with wall network preparation
---

### Sequential Processing for Complete Model Assembly

**Purpose**  
Execute a structured sequence of operations to assemble a complete model, including wall network preparation as a foundational step.

**When to Use**  
When assembling a model requiring wall solids, room boundaries, floor slabs, and door openings, with starting_stock containing `assembled_plan`, `wall_axes`, `split_axes`, and `wall_network`.

**Inputs / Expected Context**  
- `assembled_plan` (from stitching fragmented sheets)  
- `wall_axes` (extracted from the plan)  
- `split_axes` (from splitting intersections)  
- `wall_network` (from welding endpoints)  
- `wall_solids` (from extruding walls)  

**Workflow**  
1. **Extrude Walls**: Use `extrude_walls` to generate full-height wall solids (`wall_solids`).  
2. **Prepare Wall Network**: [reuse skill: wall-network-preparation | when: after extrude_walls | provides: wall_network and room_boundaries]  
3. **Build Floor Slabs**: Execute `build_floor_slabs` to create floor slabs (`floor_slabs`) using room boundaries.  
4. **Resolve Door Positions**: Run `resolve_door_positions` to determine door placements in model coordinates (`door_positions`).  
5. **Cut Openings**: Apply `cut_openings` to create openings in walls based on door positions (`walls_with_openings`).  
6. **Publish**: Finalize the model by publishing all artifacts (`assembled_plan`, `floor_slabs`, `walls_with_openings`).  

**Verification**  
Confirm the presence of `wall_network`, `room_boundaries`, `floor_slabs`, and `walls_with_openings` in the inventory after execution.  

**Constraints / Guardrails**  
- Must execute in the specified order; skipping any step voids the model.  
- Requires `assembled_plan`, `wall_axes`, `split_axes`, and `wall_network` as foundational inputs.  
- Cannot omit wall network preparation, as it is critical for room boundaries and subsequent steps.  

**Output**  
- `floor_slabs` (constructed floor surfaces)  
- `walls_with_openings` (walls with resolved door openings)  
- `assembled_plan` (final registered drawing)
