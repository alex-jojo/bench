---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify required outputs through their designated processing tools. Use the tool's described production to guide workflow, not intermediate results. Track dependencies from starting_stock to target outputs.

1. Verify available_outputs contains floor_slabs, walls_with_openings, door_positions before publishing
2. Use starting_stock components: assembled_plan, metric_mosaic
3. Always call build_floor_slabs when floor_slabs is required
4. Avoid redundant processing: only execute extrude_walls and cut_openings for wall construction
5. Use inspect to confirm all required outputs are present in confirmed inventory before publishing

6. Always call cut_openings after resolve_door_positions to create walls_with_openings
7. Verify calibration status for metric_mosaic by explicitly running calibrate_mosaic, calibrate_east_sheet, and calibrate_west_sheet
8. Apply split_intersections to wall_solids before final assembly

**Key Workflow Steps**
- Always check available_outputs before processing. Process wall axes before tracing rooms. Use trace_rooms to define spatial boundaries for floor slabs.
- Follow dependency chain: calibrate → extract → split → weld → resolve → door_positions
- Follow dependency chain: wall_network → room_boundaries → floor_slabs
- Verify critical inputs (door_positions, wall_axes, split_axes) exist before proceeding
- Use inspect to confirm all required artifacts are present before publishing
- Avoid repeating completed processing operations
- Only call publish when all deliverables are confirmed in inventory
- Reuse split_axes and wall_network when available


## Recommended Processing Order

1. trace_rooms → 2. build_floor_slabs → 3. extrude_walls → 4. resolve_door_positions → 5. cut_openings
This sequence ensures each step builds on previous outputs and avoids conflicts between wall solids and openings.

## Reference: Critical Operations

For detailed examples of required processing sequences and dependency validation, see references/critical_operations.md