---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
### Starting Stock
- **assembled_plan** and **split_axes** (or **metric_mosaic**) bypass **stitch_sheets** and **calibrate_*** tools.
- **wall_solids** may be present in starting_stock, making **extrude_walls** optional.

### Prerequisites by Target
#### For **complete_model** publication:
1. **floor_slabs** (requires: **build_floor_slabs** after **trace_rooms** and **build_wall_footprints**)
2. **walls_with_openings** (requires: **cut_openings** after **extrude_walls** and **resolve_door_positions**)

#### For **walls_with_openings**:
- **extrude_walls** must produce **wall_solids** (requires **wall_footprints** from **build_wall_footprints**)
- **resolve_door_positions** must precede **cut_openings**
- **trace_rooms** is not required for this deliverable (FP08/R06, R14)

### Operation Dependencies
1. **build_wall_footprints** requires:
   - **wall_network** (from **weld_endpoints**)
   - **split_axes** (from **split_intersections**)
2. **trace_rooms** requires:
   - **wall_network**
   - **assembled_plan**
3. **extrude_walls** requires **wall_footprints**
4. **cut_openings** requires:
   - **wall_solids** (from **extrude_walls** or starting_stock)
   - **door_positions** (from **resolve_door_positions**)

### Terminal Acceptance
- **publish** requires:
  - **floor_slabs** and **walls_with_openings** in inventory
  - **floor_slabs** is mandatory for **complete_model** (FP08/R03, R08, R15)
  - **walls_with_openings** is mandatory for **complete_model** (FP08/R04, R09, R18)

### Rejected Operations
- **trace_rooms** invalid for **walls_with_openings** (FP08/R06, R14)
- **calibrate_east/west_sheet** and **stitch_sheets** skipped if **assembled_plan** and **split_axes** are in starting_stock (FP08/R13, R20)
- **build_floor_slabs** skipped without **wall_footprints** or **room_boundaries** (FP08/R08, R15)

### Conflicts Resolved
- **floor_slabs** vs. **walls_with_openings**: Both required for **complete_model** (FP08/R03, R08, R15). No overlap in prerequisites.
- **trace_rooms** vs. **resolve_door_positions**: **trace_rooms** is irrelevant for **walls_with_openings** (FP08/R06, R14).