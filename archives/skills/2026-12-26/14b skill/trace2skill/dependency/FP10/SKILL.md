# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Inventory Verification
Check starting_stock and required_output to identify missing components before acting. Prioritize reusing existing artifacts (e.g., assembled_plan, wall_network) to minimize calls. Avoid redundant processing by executing only steps that generate missing deliverables (e.g., floor_slabs, walls_with_openings).

## Base-to-Detail Construction Sequence
Follow this dependency chain: 1) Foundational elements (build_floor_slabs, build_wall_footprints, extrude_walls) → 2) Detail elements (resolve_door_positions, cut_openings) → 3) Final calibration (calibrate_mosaic). This ensures prerequisites are completed before downstream steps and prevents voiding earlier processing.

## Critical Workflow Validation
1. **Dependency Verification**: Use the `inspect` tool to confirm all required inputs exist before executing processing steps. For example, `cut_openings` requires both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).
2. **Deliverable Alignment**: Map processing steps to deliverable requirements. When targeting `walls_with_openings`, prioritize generating `wall_solids` and `door_positions` before using `cut_openings`. Avoid irrelevant steps like `build_wall_footprints` unless explicitly required.
3. **Submission Verification**: Before calling `publish`, use `inspect` to confirm all required artifacts are present in available_outputs. The `complete_model` deliverable requires `floor_slabs` and `walls_with_openings`, which depend on `room_boundaries` (from `trace_rooms`) and `wall_solids`/`door_positions` respectively.
4. **Output Dependency Mapping**: Explicitly track tool dependencies:
   - `floor_slabs` → `build_floor_slabs` (requires `room_boundaries` from `trace_rooms`)
   - `walls_with_openings` → `cut_openings` (requires `wall_solids` from `extrude_walls` and `door_positions` from `resolve_door_positions`)
   - `metric_mosaic` → `calibrate_mosaic` (requires `assembled_plan` from `stitch_sheets`)


## Workflow Validation Checkpoints

### 1. Dependency Verification
Always inspect `episode_completed_operations` to confirm prerequisites are met before executing downstream tools.

### 2. Inventory Reuse
Use the `inspect` tool to verify outputs in `starting_stock` and `available_outputs` before initiating new processing.

### 3. Submission Readiness
Only call `publish` when all required deliverables are explicitly listed in `available_outputs` with no missing dependencies.


### 4. Calibration Prioritization
Always execute `calibrate_mosaic` before extracting structural elements. This ensures the coordinate system is validated first, preventing misalignment in downstream operations like `extract_wall_axes` and `resolve_door_positions`.

### 5. Geometric Dependency Sequence
Follow this sequence: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions`. This creates a stable wall network before resolving positional data.

- [output-dependencies](references/output-dependencies.md)

## File references/output-dependencies.md

---
title: Output Dependencies
---

# Tool-to-Output Mapping

Each tool produces specific artifacts. Verify these dependencies to avoid missing required outputs:

| Tool                     | Produces                |
|--------------------------|-------------------------|
| resolve_door_positions   | door_positions          |
| calibrate_east_sheet     | east_metric             |
| calibrate_west_sheet     | west_metric             |
| stitch_sheets            | assembled_plan          |
| calibrate_mosaic         | metric_mosaic           |
| extract_wall_axes        | wall_axes               |
| split_intersections      | split_axes              |
| weld_endpoints           | wall_network            |
| build_wall_footprints    | wall_footprints         |
| extrude_walls            | wall_solids             |
| cut_openings             | walls_with_openings     |
| trace_rooms              | room_boundaries         |
| build_floor_slabs        | floor_slabs             |

