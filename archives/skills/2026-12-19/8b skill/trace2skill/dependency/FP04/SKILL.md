---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Key Workflow Principles

1. **Foundational First**: Complete base operations (`extrude_walls` → `wall_solids`) before dependent tools. Resolve door positions (`resolve_door_positions`) before cutting openings (`cut_openings`).

2. **Dependency Prioritization**: Always create foundational outputs first: `extrude_walls` before `cut_openings`, `stitch_sheets` before `calibrate_east_sheet`. Missing prerequisites cause processing failures.

3. **Topological Processing**: Process in sequential order: `build_wall_footprints` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `extrude_walls` → `cut_openings`.

4. **Leverage Starting Stock**: Inspect `available_outputs` first. Reuse pre-existing artifacts like `assembled_plan` and `metric_mosaic` directly from starting stock.

5. **Final Verification**: Use `inspect` after every step to confirm required outputs exist. Publish only when all dependencies (e.g., `walls_with_openings`, `room_boundaries`) are in inventory.

6. **Positional Data Sequencing**: Resolve door positions (`resolve_door_positions`) before cutting openings (`cut_openings`). Positional data must precede modification operations.

7. **Artifact Verification**: Confirm all required deliverables (e.g., `floor_slabs`, `walls_with_openings`, `room_boundaries`) are present in inventory before using `publish`.

### Dependency Validation Checklist
- Verify outputs from starting_stock are not redundant
- Confirm each processing step's output is explicitly needed for next operations
- Check for missing components before submission

### Wall Processing Sequence
1. Extract wall axes (`extract_wall_axes`) → 2. Split intersections (`split_intersections`) → 3. Weld endpoints (`weld_endpoints`) → 4. Trace rooms (`trace_rooms`) → 5. Resolve door positions (`resolve_door_positions`) → 6. Cut openings (`cut_openings`)


## New Section

## Critical Processing Check
1. Confirm required_outputs (e.g., walls_with_openings, door_positions, floor_slabs) exist via 'inspect'
2. Execute only deliverable-specific tools: build_wall_footprints → extrude_walls → cut_openings → resolve_door_positions
3. Validate processing sequence completeness before publish
4. Avoid unrelated steps like 'trace_rooms' or 'build_floor_slabs' when not needed
5. Failure penalty: Premature publication voids the workflow