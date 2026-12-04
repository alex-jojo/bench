---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Assembled Plan Calibration
Always execute `calibrate_mosaic` on the assembled_plan before decomposing it into components. This establishes a unified coordinate system for all subsequent operations.


## Key Strategies

- **Reuse Existing Structural Outputs**: Always check starting_stock and available_outputs first. Use pre-existing artifacts like wall_network, wall_axes, and assembled_plan to avoid redundant processing.
- **Order Operations by Dependency**: Execute operations in logical sequence: 1) `build_wall_footprints` → 2) `extrude_walls` → 3) `resolve_door_positions` → 4) `cut_openings` → 5) `trace_rooms` → 6) `build_floor_slabs`. Ensure prerequisites like wall_solids are available before dependent steps.
- **Confirm Final Artifacts Before Submission**: Use `inspect` to verify required outputs (e.g., walls_with_openings, floor_slabs, room_boundaries) are in available_outputs before calling `publish`.


## Validation Checkpoints

1. After processing, immediately inspect available_outputs to confirm structural components (e.g., wall_network, wall_solids)
2. Before cutting openings, verify wall_solids exist in inventory
3. Before calibrating fragments, ensure assembled_plan is complete
4. Final submission requires both floor_slabs and walls_with_openings to be explicitly present in available_outputs.


## Structural Processing Sequence
Follow this dependency chain:
1. `extract_wall_axes` → 2. `split_intersections` → 3. `weld_endpoints` → 4. `trace_rooms`
This ensures foundational geometry is processed before deriving room boundaries, enabling systematic transformation of raw geometry into enclosures.
