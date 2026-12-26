---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Validated Workflow Sequence
Follow this sequence: trace_rooms → build_floor_slabs → extrude_walls → cut_openings → resolve_door_positions → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → calibrate_east_sheet → calibrate_west_sheet → publish

### Processing Order
Execute tools sequentially from foundational elements (walls, footprints) to functional details (doors, openings). Use `inspect` to verify available outputs before proceeding.

### Output Reuse
Leverage pre-existing outputs like wall_solids, east_metric, and source_sheets to avoid redundant processing. Only call tools when their inputs are confirmed in the inventory.

### Validation Check
Before publishing, confirm all required outputs (floor_slabs, wall_solids, walls_with_openings, assembled_plan, wall_network) are present in available_outputs. After each tool call, verify the produced output is in the confirmed inventory. If missing, re-examine input dependencies and retry with correct parameters.

### Critical Steps
- Always verify required outputs by checking the tool's 'produces' field
- Avoid irreversible actions unless essential to the task
- Follow logical sequences to generate required outputs
- Never call tools that produce invalid or non-essential outputs

### Inventory Validation
Before executing any new processing step, verify available_outputs contains all prerequisites. Use `inspect` to confirm inputs for each tool call.

### Calibration Verification
When assembling plans, always verify calibration steps (e.g., calibrate_mosaic) are completed. Confirm required artifacts (e.g., metric_mosaic, assembled_plan) are present before publication.
