---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow this sequence: calibrate_east_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish. Verify outputs at each step using inspect before proceeding. Check for east_metric and source_sheets as initial inputs. Confirm assembled_plan after stitching, and ensure wall_network/split_axes before resolving doors. Validate all required outputs (room_boundaries, floor_slabs, wall_footprints, wall_solids, walls_with_openings) before publishing.

### Required Workflow Sequence
1. Inspect initial state and confirm available_outputs
2. Run split_intersections → split_axes
3. Run weld_endpoints → wall_network
4. Run resolve_door_positions → door_positions
5. Run trace_rooms → room_boundaries
6. Run build_floor_slabs → floor_slabs
7. Run build_wall_footprints → wall_footprints
8. Run extrude_walls → wall_solids
9. Run cut_openings → walls_with_openings
10. Publish final model (publish)

### Validation Checklist
- Confirm all prerequisite outputs (split_axes, wall_network, door_positions, room_boundaries, floor_slabs, wall_footprints, wall_solids) exist before cut_openings
- Verify available_outputs includes assembled_plan, east_metric, source_sheets, west_metric
- Do not repeat completed processing operations
- Use inspect to confirm inventory state before each step

### Required Tool Mappings
- 'floor_slabs' requires explicit call to 'build_floor_slabs'
- 'metric_mosaic' requires 'calibrate_mosaic'
- 'assembled_plan' requires 'stitch_sheets'

### Output Verification
- Before publishing, verify all required outputs (e.g., `door_positions`) are present in `available_outputs`
- If an output is missing, explicitly call the tool that produces it (e.g., `resolve_door_positions` for `door_positions`)
- Use references/workflow-patterns.md for detailed step-by-step processing sequences when needed.
