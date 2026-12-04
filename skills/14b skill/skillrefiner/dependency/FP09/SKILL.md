---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

**Dependency Rules:**
1. `resolve_door_positions` requires successful completion of both `split_intersections` and `weld_endpoints` (Cluster 0).
2. `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`), which depends on `wall_network` (from `split_intersections` + `weld_endpoints`) (Cluster 1).
3. `cut_openings` requires prior execution of `resolve_door_positions` (Cluster 2).
4. `complete_model` delivery requires explicit confirmation of both `floor_slabs` and `walls_with_openings` in inventory via `inspect` before `publish` (Cluster 3).
5. `walls_with_openings` requires both `wall_solids` (from `extrude_walls`) and `door_positions` (Cluster 101).
6. Publication attempts must validate presence of `door_positions` and `walls_with_openings` in available_outputs (Cluster 100).

**Validation Protocol:**
- Use `inspect` before submission to confirm all dependencies are met.
- Strictly enforce sequence: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.
- `stitch_sheets` and fragment calibration are optional unless required by deliverable.