---
name: floor-plan-model-assembly-schema
description: |
  High-level schema for composing floor-plan models from structural and functional components
---

# Floor-Plan Model Assembly Schema

## Purpose
Define the composite workflow for generating complete floor-plan models by integrating structural geometry and functional elements through standardized sub-processes.

## When to Use
When assembling floor plans requiring both spatial structure (walls, rooms, floors) and functional openings (doors, windows) in a coordinated workflow.

## Inputs / Expected Context
- Starting stock containing `assembled_plan` and `metric_mosaic`
- Available tools: `extract_wall_axes`, `split_intersections`, `weld_endpoints`, `trace_rooms`, `build_floor_slabs`, `extrude_walls`, `resolve_door_positions`, `cut_openings`

## Workflow
1. **Structural Assembly Path**:
   - Extract wall axes (`extract_wall_axes`)
   - Split intersections (`split_intersections`)
   - Weld endpoints to form wall network (`weld_endpoints`)
   - Trace room boundaries (`trace_rooms`)
   - Build floor slabs (`build_floor_slabs`)

2. **Functional Integration Path**:
   - Extrude walls to create solids (`extrude_walls`)
   - Resolve door positions in model coordinates (`resolve_door_positions`)
   - Cut openings in wall solids (`cut_openings`)

3. Combine both paths' outputs for final model completion.

## Verification
Confirm presence of both `floor_slabs` (from structural path) and `walls_with_openings` (from functional path) in confirmed inventory before submission.

## Constraints / Guardrails
- Structural path must complete before functional path can begin
- `resolve_door_positions` requires prior completion of `extrude_walls`
- `cut_openings` requires both `wall_solids` and `door_positions`
- Cannot merge structural and functional paths into single operation

## Output
Complete floor-plan model containing:
- Structurally defined rooms with floor slabs
- Walls with scheduled openings in correct model positions
