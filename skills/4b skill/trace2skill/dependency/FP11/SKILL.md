---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order. Ensure all required outputs are confirmed in available_outputs before publication. Validate output dependencies: split_intersections → weld_endpoints → trace_rooms → build_floor_slabs → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish. Confirm floor_slabs, wall_solids, door_positions, walls_with_openings in available_outputs before executing publish.

Use inspect to verify inventory states before proceeding with critical operations. DO NOT: Skip steps, reorder operations, or proceed without confirming required inputs. Check that split_axes exists before weld_endpoints, wall_network exists before trace_rooms, and room_boundaries exists before build_floor_slabs. Always check inventory states before executing new processing.

Follow this exact sequence: calibrate_east_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions → build_wall_footprints → extrude_walls → cut_openings → publish. Validate all outputs exist before submission. Do not repeat processing steps. If an output is missing from available_outputs, infer it from starting_stock and previous operations.
