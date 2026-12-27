# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Critical Workflow & Validation
1. **Initial Verification**: Confirm inventory contains `assembled_plan`, `wall_axes`, `split_axes` before starting
2. **Mandatory Sequence**: build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings
3. **Validation Checkpoints**:
   - `wall_solids` must exist before `cut_openings`
   - `walls_with_openings` required before `build_floor_slabs`
4. **Final Steps**:
   - Trace rooms (`trace_rooms`) → build floor slabs (`build_floor_slabs`)
   - Verify all outputs in inventory before submitting

## Submission Requirements
Ensure inventory contains: `assembled_plan`, `door_positions`, `floor_slabs`, `metric_mosaic`, `room_boundaries`, `wall_axes`, `wall_network`, `wall_solids`, `walls_with_openings`

## Dependency Rules
- Never repeat processing; use only outputs from starting_stock and confirmed inventory
- Walls must be extruded (wall_solids) before openings (walls_with_openings)
- Door positions (door_positions) must resolve before cutting openings


## Workflow Patterns
See [references/workflow-patterns.md](references/workflow-patterns.md) for detailed patterns

### Wall Network Formation
1. Run weld_endpoints on initial stock to produce wall_network
2. Confirm wall_network in available_outputs before trace_rooms

### Room Tracing
1. Requires wall_network as input
2. Produces room_boundaries needed for floor slabs

### Direct Floor Slab Construction
1. Use build_floor_slabs with room_boundaries
2. Bypasses wall_solids/extrude_walls steps

### Calibration
1. Always stitch_sheets before calibrate_mosaic

## File references/workflow-patterns.md

## Critical Workflow Patterns

### Wall Network Formation
1. Run weld_endpoints on initial stock to produce wall_network
2. Confirm wall_network in available_outputs before trace_rooms

### Room Tracing
1. Requires wall_network as input
2. Produces room_boundaries needed for floor slabs

### Direct Floor Slab Construction
1. Use build_floor_slabs with room_boundaries
2. Bypasses wall_solids/extrude_walls steps

### Calibration
1. Always stitch_sheets before calibrate_mosaic

