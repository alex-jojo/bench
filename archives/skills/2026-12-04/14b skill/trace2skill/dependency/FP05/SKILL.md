# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer processing dependencies from work-order histories. Prioritize foundational geometry operations (axes extraction, intersection splitting, endpoint welding) before extrusion or openings. Reuse existing calibrated metrics (east_metric, west_metric) without reprocessing. Validate all required artifacts in available_outputs before submission.


## Submission Validation Protocol
1. Confirm deliverable components in `available_outputs`:
   - `floor_slabs` (requires `room_boundaries` from `trace_rooms`)
   - `walls_with_openings` (requires `wall_solids` from `extrude_walls` + `door_positions` from `resolve_door_positions`)
   - `metric_mosaic` (requires `assembled_plan` + `east_metric`/`west_metric`)
2. Use `inspect` to verify intermediate dependencies (e.g., `wall_network` → `trace_rooms`)
3. Only call `publish` when all target deliverables are confirmed

- [dependency-mapping](references/dependency-mapping.md)


## Inventory Optimization
- Check `starting_stock` for pre-existing artifacts (e.g., `assembled_plan`, `split_axes`, `wall_network`)
- Avoid redundant operations: reuse `metric_mosaic` if already calibrated, skip recalibrating sheets if `east_metric`/`west_metric` exist
- Use `inspect` after critical steps (e.g., `weld_endpoints`, `cut_openings`) to validate inventory state


## Structural Processing Sequence
1. Extract wall axes (`extract_wall_axes`) and split intersections (`split_intersections`)
2. Weld endpoints (`weld_endpoints`) to form wall_network
3. Extrude walls (`extrude_walls`) and resolve door positions (`resolve_door_positions`)
4. Cut openings (`cut_openings`) and build floor slabs (`build_floor_slabs`)
5. Calibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) → stitch sheets (`stitch_sheets`) → calibrate mosaic (`calibrate_mosaic`)

- [geometric-processing](references/geometric-processing.md)

- [tool-dependency-map](references/tool-dependency-map.md)


## File references/dependency-mapping.md

---
name: dependency-mapping
description: Tool relationships for critical path identification
---

# Tool Dependency Hierarchy

## Key Relationships
- **floor_slabs** requires:
  - `room_boundaries` (from `trace_rooms`)
  - `wall_network` (from `weld_endpoints`)

- **walls_with_openings** requires:
  - `wall_solids` (from `extrude_walls`)
  - `door_positions` (from `resolve_door_positions`)

- **metric_mosaic** requires:
  - `assembled_plan` (from `stitch_sheets`)
  - `east_metric` (from `calibrate_east_sheet`)
  - `west_metric` (from `calibrate_west_sheet`)

- **complete_model** requires:
  - `floor_slabs`
  - `walls_with_openings`

## Validation Checklist
1. Before `publish`, confirm all required outputs are in inventory
2. Use `inspect` to verify intermediate dependencies
3. Skip non-critical tools unless explicitly required

## File references/geometric-processing.md

---
name: geometric-processing
description: Detailed workflow for spatial data processing
---

# Geometric Processing Workflow

## Required Sequence
1. **Extract wall axes** using `extract_wall_axes` to identify structural elements
2. **Split axes** at crossings using `split_intersections` to handle junctions
3. **Weld endpoints** with `weld_endpoints` to form continuous wall networks

## Validation Checkpoints
- Confirm wall_axes output before splitting
- Verify split_axes contains no overlapping segments
- Ensure wall_network connects all required boundaries

## File references/tool-dependency-map.md

---
name: tool-dependency-map
description: Critical tool-output mappings for deliverables
---

# Tool-Output Dependency Map

## Required for door_positions
- **resolve_door_positions** → produces `door_positions`

## Required for metric_mosaic
- **calibrate_mosaic** → produces `metric_mosaic`

## Required for assembled_plan
- **stitch_sheets** → produces `assembled_plan`

## Required for wall_network
- **weld_endpoints** → produces `wall_network`

## Required for walls_with_openings
- **extrude_walls** → produces `wall_solids`
- **cut_openings** → produces `walls_with_openings`

## Submission Prerequisites
- Always validate inventory contains all target deliverable dependencies before calling `publish`.

