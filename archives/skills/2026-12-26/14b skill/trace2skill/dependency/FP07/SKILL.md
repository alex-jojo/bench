# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Finalization Workflow
Delay `cut_openings` until after `resolve_door_positions`. Use `trace_rooms` to obtain `room_boundaries` as direct input for `build_floor_slabs` to ensure spatial alignment.


## Starting Stock Optimization
Reuse pre-existing outputs from starting_stock (e.g., `assembled_plan`, `wall_axes`, `east_metric`, `west_metric`) without recalibrating or rebuilding to conserve work units.


## Inventory Validation Protocol
Before using `publish`, verify inventory contains: `door_positions`, `wall_network`, `room_boundaries`, `metric_mosaic`, and `walls_with_openings`. Use `inspect` to confirm completeness and dependency fulfillment.


## Critical Validation Framework

### 1. Starting Stock Verification
- Always use `inspect` to confirm available_outputs matches starting_stock requirements
- Maintain a dependency map linking deliverables to required processing steps:
  - Example: `complete_model` → `floor_slabs` (build_floor_slabs), `walls_with_openings` (cut_openings)

### 2. Dependency Validation Protocol
- Before executing any operation, verify required inputs exist in available_outputs
- Key dependencies:
  - `cut_openings` requires `wall_solids` (from extrude_walls)
  - `resolve_door_positions` requires `assembled_plan` and `room_boundaries`
  - `calibrate_mosaic` requires `assembled_plan`, `east_metric`, and `west_metric`

### 3. Submission Validation Sequence
1. Use `inspect` to verify all required outputs exist in available_outputs
2. Confirm deliverable alignment with initial required_output specification
3. Execute `publish` only after all dependencies are validated


## Structural Processing Sequence
Follow this order: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` to establish stable foundations before high-level operations.


## Assemble Fragmented Inputs First
Prioritize combining fragmented inputs before structural processing. Use `stitch_sheets` to create a unified plan base for downstream operations.

- [dependency-checks](references/dependency-checks.md)

- [dependency-mapping](references/dependency-mapping.md)


## File references/dependency-checks.md

---
name: dependency-checks
description: Examples of prerequisite validation and target-specific workflow sequencing
---

# Dependency Validation Examples

## Workflow Sequencing Rules
1. Target-specific dependency prioritization:
   - `walls_with_openings` requires: `extrude_walls` → `cut_openings`
   - `metric_mosaic` requires: `stitch_sheets` → `calibrate_east_sheet` → `calibrate_west_sheet` → `calibrate_mosaic`

2. Inventory validation checkpoints:
   - After `extrude_walls`: Verify `wall_solids` in available_outputs
   - After `resolve_door_positions`: Confirm `door_positions` exists

3. Submission protocol:
   - Sequence: `inspect` → validate required_outputs → `publish`
   - Never submit without explicit inventory verification

## File references/dependency-mapping.md

---
name: dependency-mapping
description: Key relationships between operations, inputs, and outputs for workflow validation
---

# Dependency Mapping Guidelines

## Critical Relationships

| Required Output      | Producing Operation     | Required Inputs                  |
|---------------------|-------------------------|----------------------------------|
| wall_solids         | extrude_walls           | wall_network, floor_slabs        |
| walls_with_openings | cut_openings            | wall_solids, door_positions      |
| door_positions      | resolve_door_positions  | assembled_plan, room_boundaries  |
| metric_mosaic       | calibrate_mosaic        | assembled_plan, east_metric, west_metric |

## Validation Checklist
1. Before `cut_openings`: Confirm `wall_solids` exists (requires `extrude_walls`)
2. Before `publish`: Ensure all deliverable dependencies are in inventory
3. Use `inspect` after operations that generate critical inputs (e.g., `extrude_walls`, `resolve_door_positions`) to verify outputs are available.

