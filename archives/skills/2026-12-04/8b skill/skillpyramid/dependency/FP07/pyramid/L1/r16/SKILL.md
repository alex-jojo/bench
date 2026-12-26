---
name: dependency-fp07-r16
description: |
  Sequential Processing for Complete Model Assembly with Reused Wall Network Preparation
---

# Sequential Processing for Complete Model Assembly with Reused Wall Network Preparation  
**Supported Rules:**  
1. **Room Boundaries First:** `trace_rooms` must precede `build_floor_slabs` to establish room boundaries for slab creation.  
2. **Door Position Resolution:** `resolve_door_positions` requires `wall_solids` (from `extrude_walls`) to locate openings in model coordinates.  
3. **Openings Integration:** `cut_openings` depends on both `door_positions` and `wall_solids` to generate `walls_with_openings`.  
4. **Final Publication:** `publish` is valid only when `floor_slabs`, `walls_with_openings`, and `assembled_plan` are in the inventory.  

# Sequential Processing for Complete Model Assembly

## Purpose
Execute a sequence of operations to assemble a complete model, leveraging a reusable wall network preparation workflow.

## When to Use
When assembling a model from fragmented sheets and requiring room boundaries, floor slabs, door positions, and openings as prerequisites for final publication.

## Inputs / Expected Context
- `assembled_plan` (from stitching fragmented sheets)
- `wall_solids` (from extruded walls)
- `source_sheets` (fragmented plan components)
- `wall_axes` (extracted from the plan)

## Workflow
1. [reuse skill: wall-network-preparation | when: wall axes and intersections are available | provides: wall network and room boundaries]
2. **Build Floor Slabs:** Execute `build_floor_slabs` to create floor slabs based on room boundaries.
3. **Resolve Door Positions:** Run `resolve_door_positions` to determine door placements using wall solids.
4. **Cut Openings:** Apply `cut_openings` to generate walls with openings using door positions and wall solids.
5. **Publish:** Finalize the model with `publish` when all required artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are present.

## Verification
Confirm the presence of `wall_network`, `room_boundaries`, `floor_slabs`, `door_positions`, `walls_with_openings`, and `assembled_plan` in the inventory after execution.

## Constraints / Guardrails
- Must execute the wall network preparation sequence first; skipping it voids subsequent steps.
- Requires `assembled_plan` and `wall_axes` as foundational inputs.
- Cannot be used independently of downstream tasks requiring room boundaries or floor slabs.

## Output
- `floor_slabs` (completed floor structures)
- `walls_with_openings` (walls with integrated door openings)
- `assembled_plan` (final registered drawing)
