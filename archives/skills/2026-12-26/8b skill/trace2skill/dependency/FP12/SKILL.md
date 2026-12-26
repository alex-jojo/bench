# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Critical Workflow Requirements
1. **Pre-Submission Validation**: Verify all deliverable requirements (e.g., `walls_with_openings`, `floor_slabs`) are in `available_outputs` before using `publish`.
2. **Dependency Mapping**: Track prerequisites (e.g., `walls_with_openings` requires `wall_solids` and `door_positions`); work backward from target outputs to identify missing dependencies.
3. **Core Processing Sequence**: Execute `trace_rooms` → `build_floor_slabs` for slabs; follow `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` for walls.
4. **Inventory Checks**: Use `inspect` before critical steps to validate state; avoid unrelated operations like `build_wall_footprints`.
5. **Submission Validation**: Confirm all required outputs (e.g., `assembled_plan`, `split_axes`) are present in confirmed inventory before calling `publish`.


See [references/workflow-patterns.md](references/workflow-patterns.md) for detailed patterns

## Critical Workflow Patterns

### 1. Fragment Calibration First
Calibrate assembled drawing fragments (`assembled_plan`, `metric_mosaic`) first to establish a unified metric frame.

### 2. Sequential Axis Processing
Extract axes first (`wall_axes`), split at intersections (`split_axes`), then weld endpoints (`wall_network`) to build continuous wall networks before deriving components like slabs or openings.

### 3. Dependency-Driven Order
Process from geometric foundations (walls, rooms) → structural components (slabs, solids) → detailed features (openings). Trace rooms (`room_boundaries`) before building floor slabs (`floor_slabs`) and extruding walls (`wall_solids`).

### 4. Inventory Validation
Always verify required inputs (e.g., `walls_with_openings`, `door_positions`) exist in the inventory before executing operations. Use `inspect` after critical steps to confirm outputs.

### 5. Output Reuse
Leverage pre-processed artifacts like `assembled_plan` and `metric_mosaic` from starting stock. Avoid redundant processing by checking inventory availability before initiating new operations.

### 6. Pre-Submission Check
Before publishing, inspect inventory to confirm all required artifacts (e.g., `walls_with_openings`) are present, ensuring deliverables meet specifications.


## File references/workflow-patterns.md

## Workflow Pattern: Structural Foundation First
1. `build_wall_footprints` → `extrude_walls`
2. `resolve_door_positions` → `cut_openings`

## Artifact Reuse Best Practices
- Always inspect available_outputs with `inspect` before processing
- Reuse `assembled_plan` and `metric_mosaic` when possible

## Minimize Steps
Directly produce `walls_with_openings` after door positioning

