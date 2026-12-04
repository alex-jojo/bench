---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

**Core Rules:**
1. **Wall Opening Pipeline:** To produce `walls_with_openings`, execute `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`. Confirm `door_positions` is in inventory before `cut_openings`.
2. **Floor Slab Dependency:** `build_floor_slabs` requires `room_boundaries` produced by `trace_rooms`. Always execute `trace_rooms` before `build_floor_slabs`.
3. **Pre-Assembly Optimization:** If `assembled_plan` and `door_positions` are in starting_stock, skip `calibrate_east_sheet`, `calibrate_west_sheet`, and `calibrate_mosaic`.
4. **Publication Guardrails:** 
   - Verify `walls_with_openings` and `floor_slabs` are in inventory before `publish`.
   - If `door_positions` is missing, execute `resolve_door_positions` before `cut_openings`.
   - If `floor_slabs` is not in starting_stock, explicitly execute `build_floor_slabs` before submission.
5. **Inventory First:** Use `inspect` to verify available_outputs before initiating wall processing steps to avoid redundant operations.

**Failure Mitigations:**
- `cut_openings` is mandatory for publication; ensure it is executed after `extrude_walls` and `resolve_door_positions`.
- `floor_slabs` must be explicitly generated via `build_floor_slabs` if not in starting_stock.