---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Key Rules
### Mandatory Dependencies
1. **walls_with_openings** requires: 
   - `extrude_walls` (produces `wall_solids`) 
   - `cut_openings` (requires `door_positions` and `wall_solids`) 
   - `resolve_door_positions` must precede `cut_openings` (FP09/R05/R14/R17).
2. **floor_slabs** requires: 
   - `trace_rooms` (produces `room_boundaries`) 
   - `weld_endpoints` (produces `wall_network`) precedes `trace_rooms` (FP09/R02/R11/R20).
3. **door_positions** requires: 
   - `resolve_door_positions` (FP09/R07/R15/R19) 
   - `wall_axes` in starting_stock or `extract_wall_axes` if absent (FP09/R14).

### Conditional Requirements
1. **calibrate_west_sheet** and **stitch_sheets** are required **only if** `assembled_plan` is not in starting_stock (FP09/R01 but not R12/R09).
2. **calibrate_east_sheet** is required **only if** `assembled_plan` is a deliverable component (FP09/R02/R11 but not R09).
3. **build_wall_footprints** must precede `extrude_walls` (FP09/R05/R14/R18).

### Acceptance Criteria
1. **publish** requires: 
   - `floor_slabs` and `walls_with_openings` in inventory (FP09/R18/R09/R13).
   - `door_positions` must be resolved before `publish` (FP09/R07/R15/R19).
2. **trace_rooms** requires `wall_network` (FP09/R02/R11/R20).
3. **cut_openings** requires both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) (FP09/R04/R08/R10).

### Rejected Paths
- **walls_with_openings** cannot be achieved without `extrude_walls` or `cut_openings` (FP09/R04/R08/R10/R17).
- **floor_slabs** cannot be generated without `trace_rooms` (FP09/R06/R13/R19).
- **publish** fails if `door_positions` is missing (FP09/R07/R15/R19).

### Conflicts Resolved
- **calibrate_west_sheet** vs. **assembled_plan**: FP09/R01 (required) vs. FP09/R12/R09 (optional). Resolved: conditional on `assembled_plan` presence.
- **build_floor_slabs** vs. `assembled_plan`: FP09/R06/R13/R19 (required) vs. FP09/R09 (optional). Resolved: `floor_slabs` is mandatory for deliverables.
