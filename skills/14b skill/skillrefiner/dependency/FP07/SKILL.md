---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
### Mandatory Prerequisites
1. **floor_slabs** must be produced by **build_floor_slabs**, which requires **room_boundaries** (from trace_rooms) and **wall_footprints** (from build_wall_footprints). If **floor_slabs** is missing from starting_stock, **build_floor_slabs** must execute after **trace_rooms** (requires **wall_network** from weld_endpoints and **wall_footprints** from build_wall_footprints).
2. **walls_with_openings** must be produced by **cut_openings**, which requires **door_positions** (from resolve_door_positions) and **wall_solids** (from extrude_walls or starting_stock). If **walls_with_openings** is missing from starting_stock, execute **resolve_door_positions** (requires **wall_network** from weld_endpoints, **wall_footprints** from build_wall_footprints, and **room_boundaries** from trace_rooms) → **cut_openings**.
3. **resolve_door_positions** requires **wall_network** (from weld_endpoints or starting_stock), **wall_footprints** (from build_wall_footprints), and **room_boundaries** (from trace_rooms). **wall_solids** is not a direct prerequisite for **resolve_door_positions** but is required for **cut_openings**.
4. **calibrate_east_sheet** and **calibrate_west_sheet** are optional if **east_metric** and **west_metric** are present in starting_stock.

### Optional Steps
- **split_intersections** and **weld_endpoints** are mandatory only if **wall_network** is not in starting_stock. If **wall_network** is already available, these steps can be skipped.
- **extrude_walls** is optional if **wall_solids** is present in starting_stock. Otherwise, **extrude_walls** must execute before **cut_openings**.

### Terminal Acceptance
- **complete_model** requires both **floor_slabs** (from build_floor_slabs) and **walls_with_openings** (from cut_openings). Missing either will result in publication rejection, as seen in FP07/R02 and FP07/R15.
- **publish** is valid only when **floor_slabs** and **walls_with_openings** are confirmed in available_outputs.

### Conflicts Resolved
- **resolve_door_positions** does not require **wall_solids** directly (contradicted by Cluster 100's edit). Observations (FP07/R03, R12) confirm it depends on **wall_network**, **wall_footprints**, and **room_boundaries**.
- **walls_with_openings** requires **wall_solids** (from extrude_walls or starting_stock) and **door_positions** (from resolve_door_positions), as seen in FP07/R04 and R09.
