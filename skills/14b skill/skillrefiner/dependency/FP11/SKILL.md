---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill
## Learning objective
Infer reusable processing and acceptance rules from supplied work-order histories. Follow the public task/tool interface for the current work order with explicit dependency enforcement.
```
**Core Processing Sequences**
1. Wall structure pipeline: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` (requires `wall_network` from `weld_endpoints`)
2. Door positioning pipeline: `trace_rooms` → `resolve_door_positions` (requires `room_boundaries`)
3. Wall construction pipeline: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (skippable if outputs in starting_stock)
4. Floor slabs pipeline: `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` (requires `room_boundaries`)

**Critical Dependencies**
- `cut_openings` requires `wall_solids` (from `extrude_walls`)
- `publish` requires explicit confirmation of: `floor_slabs`, `walls_with_openings`, `door_positions`
- `stitch_sheets` → `calibrate_mosaic` requires `assembled_plan` and `east_metric`/`west_metric`

**Validation Rules**
- Pre-publication validation: Confirm all required_output components exist in available_outputs
- Skip processing steps if outputs exist in starting_stock
- Dependency guards: Later steps cannot execute until prerequisite outputs are confirmed
```