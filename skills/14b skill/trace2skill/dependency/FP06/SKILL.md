# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Critical Workflow Guidelines

### 1. Calibration and Prerequisite Sequencing
- Execute `calibrate_mosaic` before geometry extraction operations (e.g., `extract_wall_axes`) to ensure coordinate alignment.
- Prioritize prerequisite operations: Resolve door positions (`resolve_door_positions`) before wall modification steps, and calibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) before stitching.

### 2. Structural Processing Sequence
Follow this construction order:
`build_wall_footprints` → `extrude_walls` (creates wall_solids) → `resolve_door_positions` → `cut_openings` (produces walls_with_openings) → `trace_rooms` → `build_floor_slabs`.
This ensures intermediate outputs like `wall_network` and `room_boundaries` are available for dependent operations.

### 3. Inventory Verification Protocols
- Inspect `starting_stock` and `available_outputs` before processing to avoid redundant steps (e.g., reuse `assembled_plan` or `metric_mosaic` if already present).
- Confirm prerequisites at each step: Verify `wall_axes` exists before splitting intersections, and ensure `room_boundaries` are complete before generating slabs.

### 4. Submission Validation
Only call `publish` when all required deliverables (e.g., `floor_slabs`, `walls_with_openings`) are explicitly listed in `available_outputs`. Avoid partial submissions based on inferred completion.


## Validation Checkpoints

- After `cut_openings`, verify `walls_with_openings` exists in inventory.
- Before `publish`, cross-check deliverable requirements against `starting_stock` and `episode_completed_operations`.
- If `inspect` reveals missing dependencies, trace back to the earliest uncompleted operation in the dependency chain.
- Always trace `room_boundaries` before building `floor_slabs` to ensure geometric alignment.

### Inspection Checklist
1. Verify `starting_stock` contains structural elements (e.g., `wall_network`, `wall_axes`).
2. Confirm required outputs (e.g., `walls_with_openings`, `floor_slabs`) are present in `available_outputs`.
3. Ensure dependencies are satisfied (e.g., `wall_solids` → `cut_openings`, `room_boundaries` → `floor_slabs`).


## Reference Materials
For detailed processing workflows, see: [Wall Processing Workflow](references/wall-processing.md)


## File references/wall-processing.md

---
name: wall-processing
description: Detailed workflow for structural component creation
---

# Wall Processing Workflow

## Required Sequence
1. **build_wall_footprints** → creates wall_footprints
2. **extrude_walls** → converts footprints to wall_solids
3. **resolve_door_positions** → locates openings in model coordinates
4. **cut_openings** → applies openings to wall_solids to create walls_with_openings

## Common Failure Patterns
- Skipping extrude_walls after wall_footprints
- Submitting before walls_with_openings is available
- Confusing wall_axes with wall_solids

## Verification Steps
After completing wall_footprints:
- Check if wall_solids exists via inspect
- Confirm door_positions are resolved before cut_openings
- Use `publish` only when walls_with_openings is in available_outputs

