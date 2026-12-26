---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always calibrate individual fragments (east/west) before assembly. Use stitch_sheets when starting_stock includes assembled_plan but fragments need calibration. Verify required_output exists in the initial state before publishing. Track output chains: wall_solids → cut_openings → walls_with_openings must be explicitly executed in order. Prioritize exact required outputs (e.g., floor_slabs) by directly calling their producing tools (e.g., build_floor_slabs).

Start with calibrate_mosaic to establish the common frame. Follow this sequence: extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs. Reuse assembled_plan and metric_mosaic from starting_stock. Validate all required outputs (floor_slabs, wall_solids, door_positions) before publishing.

Use inspect to verify inventory state before each operation. Only publish when all deliverables (assembled_plan, metric_mosaic, door_positions) are confirmed in available_outputs. Avoid reprocessing confirmed outputs. Check initial state and target to identify dependencies. Follow sequential dependencies as demonstrated in successful runs.

### Dependency Order
Always follow: build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs. Ensure intermediate outputs (wall_network, assembled_plan) are available before proceeding.

### Starting Stock Reuse
Check available_outputs for pre-existing artifacts like assembled_plan, metric_mosaic, and door_positions to avoid redundant processing.

### Pre-Validation Checks
1. Confirm wall_network exists before extruding walls
2. Check assembled_plan availability before resolving door positions
3. Ensure metric_mosaic is present when calibrating fragments

### Submission Rule
Only use publish when all required outputs (floor_slabs, walls_with_openings, assembled_plan) are confirmed in available_outputs.
