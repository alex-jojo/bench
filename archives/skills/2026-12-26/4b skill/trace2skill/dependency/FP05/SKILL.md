---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Check starting_stock outputs first. Reuse pre-calibrated metrics (east_metric/west_metric) from starting stock to avoid redundant calibration calls.

Follow this sequence: calibrate_east_sheet → calibrate_west_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings. Use inspect after each major step to verify available_outputs.

Only publish when all required artifacts (door_positions, wall_network, assembled_plan) are confirmed in inventory. Avoid reprocessing already completed operations. Always confirm critical outputs (e.g. floor_slabs, wall_network) exist in available_outputs before using publish.

Always inspect the inventory before processing to ensure all dependencies from starting_stock are available. Do not repeat completed processing operations. Prioritize reusing pre-existing outputs like assembled_plan and wall_axes to avoid redundant processing.

Verify tool relevance to target output before execution. Follow required processing order: extrude_walls → cut_openings. Avoid premature use of non-critical tools like trace_rooms until their inputs are available.

Always call build_floor_slabs explicitly. Verify available_outputs after each tool call. Check for required outputs before publishing. Track inventory changes after each processing step. Never assume other tools will produce required outputs.

**Required Processing Steps**
- For deliverable "door_positions": explicitly call `resolve_door_positions` after wall processing
- For deliverable "metric_mosaic": call `calibrate_mosaic` after stitching sheets

**Inventory Verification**
- After each tool call, check `available_outputs` for new artifacts
- Before publishing, confirm all required deliverables are in `available_outputs`

**Tool-Specific Rules**
- Use `resolve_door_positions` for door positioning
- Use `stitch_sheets` to assemble plan fragments

Always verify required outputs are explicitly generated through valid processing steps. Check available_outputs before publishing. Adhere strictly to required_output specifications. Include all critical processing steps even if intermediate steps seem redundant.


## Workflow Validation Checks

## Workflow Validation Checks

1. Confirm all required processing steps are included in the workflow
2. Ensure operations follow logical sequence
3. Verify tool outputs directly contribute to target deliverable
4. Avoid using non-essential tools until their inputs are available