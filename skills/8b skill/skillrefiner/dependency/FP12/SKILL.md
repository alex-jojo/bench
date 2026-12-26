---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### 1. walls_with_openings
- **Required sequence**: extrude_walls → resolve_door_positions → cut_openings
- **Prerequisites**: wall_solids (from extrude_walls), door_positions (from resolve_door_positions)
- **Invalid path**: build_wall_footprints cannot produce walls_with_openings (FP12/R06)
- **Critical check**: cut_openings must execute after both wall_solids and door_positions are available

### 2. floor_slabs
- **Required sequence**: weld_endpoints → trace_rooms → build_floor_slabs
- **Prerequisites**: wall_network (from weld_endpoints or extract_wall_axes/split_intersections)
- **Flexibility**: split_intersections is optional for axis preparation
- **Critical check**: trace_rooms must execute after weld_endpoints (FP12/R03, R15)

### 3. complete_model
- **Mandatory step**: build_floor_slabs is required for floor_slabs (FP12/R04, R08, R16)
- **Required outputs**: walls_with_openings, floor_slabs, and wall_solids
- **Invalid omission**: Missing build_floor_slabs directly causes publication rejection

### 4. door_positions
- **Required for**: cut_openings and walls_with_openings
- **Producer**: resolve_door_positions (FP12/R07, R14)
- **Critical check**: resolve_door_positions must execute before cut_openings

### 5. Wall network formation
- **Options**: extract_wall_axes → split_intersections → weld_endpoints
- **Alternative**: direct weld_endpoints without axes splitting
- **Critical check**: weld_endpoints must precede trace_rooms

### 6. Calibration tools
- **Not required for**: walls_with_openings, floor_slabs, or complete_model
- **Exception**: calibrate_mosaic may be used for assembled_plan but not mandatory

## Acceptance requirements
- **Submission condition**: All required outputs (walls_with_openings, floor_slabs, etc.) must be in available_outputs
- **Failure cases**: Missing door_positions (FP12/R07), missing floor_slabs (FP12/R04), or missing walls_with_openings (FP12/R02)
- **Terminal acceptance**: publish is executed only when all deliverable outputs are confirmed

## Exceptions and fallbacks
- **Alternative paths**: split_intersections can replace extract_wall_axes for axis preparation
- **Invalid tools**: build_wall_footprints is incompatible with walls_with_openings
- **Untested dependencies**: Calibration tools (calibrate_east_sheet, etc.) are not required for any deliverable

