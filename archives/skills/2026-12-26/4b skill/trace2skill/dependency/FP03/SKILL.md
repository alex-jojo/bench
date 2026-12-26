---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



### Key Principles
- Always reuse available outputs (e.g., east_metric, west_metric) before recalibration
- Process axes → split intersections → weld endpoints for coherent wall networks
- Publication requires confirmation of all required artifacts (e.g., floor_slabs) in inventory
- Use 'inspect' after critical steps (cut_openings, weld_endpoints) to verify inventory changes
- Execute 'calibrate_mosaic' before 'publish' and confirm 'metric_mosaic' is present in available_outputs



### Processing Sequence
1. Extract wall axes
2. Split intersection axes
3. Weld coincident endpoints
4. Extrude walls
5. Trace room boundaries
6. Resolve door positions
7. Cut openings
8. Calibrate east/west sheets → assembled_plan



### Calibration & Inventory
- Prioritize axes/intersections before resolution steps
- Reuse east_metric/west_metric and source_sheets to avoid recalibration
- Always check available_outputs for required artifacts (e.g., walls_with_openings) before publishing


## Publication Check

Do not call 'publish' until all required outputs (e.g., 'door_positions', 'walls_with_openings') are confirmed in available_outputs. Use 'inspect' to validate inventory before publication. Check 'episode_completed_operations' to prevent redundant processing.

## Leverage Starting Stock

Check the starting_stock for pre-existing outputs like "wall_axes" and "split_axes". Reuse these to avoid redundant processing and save work units.

## Tool Dependency Order

Process tools in sequence: wall_network → room_boundaries → floor_slabs. Ensure each step depends on validated outputs from prior steps.

## Final Step Execution

Call "build_floor_slabs" immediately when wall network and room boundaries are confirmed. Do not delay until the last moment.