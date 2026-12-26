# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


See [references/dependency-checklist.md](references/dependency-checklist.md) for full workflow validation patterns


## Validation Checkpoints

- After `stitch_sheets`, verify `assembled_plan` is in inventory
- Before `calibrate_mosaic`, confirm `east_metric` and `west_metric` are available
- Before `publish`, inspect for all required deliverables using `inspect`
- Always verify `wall_network` existence before `trace_rooms`
- Confirm `room_boundaries` are present before `build_floor_slabs`
- Validate presence of `walls_with_openings` and other target artifacts in available_outputs before submission


## Critical Workflow Patterns

### 1. Assemble Fragments First
Prioritize `stitch_sheets` to unify drawing fragments before processing structural elements. This creates a consistent base for subsequent operations and prevents conflicts from unaligned inputs.

### 2. Optimize with Starting Stock
Always inspect starting_stock first. Reuse pre-existing outputs like `assembled_plan`, `wall_axes`, `east_metric`, and `west_metric` to avoid redundant processing.

### 3. Follow Geometric Processing Sequence
Process architectural elements in this order: extract_axes → split_intersections → weld_endpoints → extrude_walls → resolve_door_positions → cut_openings. This ensures dependencies are resolved before downstream operations.

### 4. Prioritize Room Boundary Definition
Execute `trace_rooms` immediately after `wall_network` creation. Ensure room boundaries are defined before generating floor slabs to maintain spatial dependencies.

### 5. Direct Output Targeting
Focus only on missing steps required for the deliverable. Skip unnecessary operations like floor slab construction if they don't contribute to the final output.


## Submission Validation Protocol
Before calling `publish`, inspect the inventory to confirm all required artifacts are present. Required deliverables include:
- `walls_with_openings`
- `room_boundaries`
- `floor_slabs`
- `metric_mosaic` (if applicable)
Use the `inspect` tool if needed to verify completeness and avoid submission errors.


## Dependency Sequencing Rules
Process operations in sequences where later steps depend on earlier outputs. Example chains:
- `extrude_walls` → `resolve_door_positions` → `cut_openings`
- `build_wall_footprints` → `extrude_walls` → `cut_openings`
Verify prerequisites exist in available_outputs before executing dependent operations.


## Inventory Reuse Strategy
Always check starting_stock for pre-existing outputs like `assembled_plan`, `wall_network`, `wall_axes`, and `split_axes` before initiating new processing. Reuse available resources to minimize calls and avoid redundant calculations.


## Geometry Processing Sequence
Follow this order for spatial structure generation: 1. `extract_wall_axes`, 2. `split_intersections`, 3. `weld_endpoints`, 4. `trace_rooms`, 5. `build_floor_slabs`. This sequence resolves dependencies before final output generation.


## Calibration Order
Prioritize calibrating individual drawing fragments before assembly. Execute `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric` outputs before using `stitch_sheets` to ensure alignment accuracy.


## File references/dependency-checklist.md

---
name: dependency-checklist
description: Critical processing sequence validation patterns
---

# Dependency Validation Checklist

## Wall System Workflow
1. **wall_footprints** → `build_wall_footprints`
2. **wall_axes** → `extract_wall_axes`
3. **split_axes** → `split_intersections`
4. **wall_network** → `weld_endpoints`
5. **wall_solids** → `extrude_walls`
6. **door_positions** → `resolve_door_positions`
7. **walls_with_openings** → `cut_openings`

## Validation Triggers
- After `extrude_walls`: Confirm wall_solids in available_outputs
- After `resolve_door_positions`: Confirm door_positions exists
- Before `cut_openings`: Verify wall_solids is present
- Before `publish`: Confirm walls_with_openings exists

## Error Patterns to Avoid
- Assuming door_positions = completed openings
- Skipping extrude_walls before cut_openings
- Publishing without walls_with_openings

