---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules

### Calibration and assembly
- If west_metric is in starting_stock, calibrate_east_sheet is sufficient for stitch_sheets (FP09/R02)
- Otherwise, calibrate_east_sheet and calibrate_west_sheet are required for stitch_sheets
- stitch_sheets produces assembled_plan which is prerequisite for wall processing

### Wall network formation
- extract_wall_axes must precede split_intersections (FP09/R01, FP09/R12)
- split_intersections must precede weld_endpoints (FP09/R01, FP09/R12)
- weld_endpoints is required for resolve_door_positions (FP09/R01, FP09/R12)
- resolve_door_positions is mandatory before publication (FP09/R07, FP09/R15)

### Wall construction
- build_wall_footprints is optional but may be required if wall network coherence is not ensured via weld_endpoints
- extrude_walls must precede cut_openings (FP09/R05, FP09/R14)
- resolve_door_positions must precede cut_openings (FP09/R05, FP09/R14)
- cut_openings produces walls_with_openings which is required for publication (FP09/R05, FP09/R14)

### Floor construction
- trace_rooms must precede build_floor_slabs (FP09/R09, FP09/R16)
- room_boundaries is prerequisite for build_floor_slabs (FP09/R11, FP09/R20)
- build_floor_slabs produces floor_slabs required for publication (FP09/R02, FP09/R18)

### Publication requirements
- publish requires floor_slabs (build_floor_slabs) and walls_with_openings (cut_openings) (FP09/R06, FP09/R17)
- door_positions is mandatory prerequisite for publication (FP09/R07, FP09/R15)

## Acceptance criteria
- All required outputs must be present in inventory before publish
- No irreversible processing failures in execution path
- No missing mandatory operations (e.g., resolve_door_positions)

## Key observations
["FP09/R02: east_metric in starting_stock allows skipping west calibration","FP09/R01: extract_wall_axes → split_intersections → weld_endpoints sequence","FP09/R05: extrude_walls → cut_openings sequence","FP09/R12: weld_endpoints required for resolve_door_positions","FP09/R15: resolve_door_positions mandatory for publication","FP09/R17: walls_with_openings required for publication"]

confidence":0.95
