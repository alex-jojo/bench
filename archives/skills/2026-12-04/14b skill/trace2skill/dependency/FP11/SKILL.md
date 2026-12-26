# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from work-order histories. For each deliverable, explicitly:
1. Map required components to their production pipeline (e.g., walls_with_openings requires extrude_walls + cut_openings)
2. Verify available_outputs contains all required artifacts before submission
3. Prioritize critical path operations (wall generation, openings) before optional steps (door positioning)


## Deliverable Dependency Examples
- For `complete_model`: Ensure `floor_slabs` (from `build_floor_slabs`) and `walls_with_openings` (from `cut_openings` → `wall_solids` → `extrude_walls`) are present.
- For `metric_mosaic`: Verify `assembled_plan` (from `stitch_sheets`) and calibrated fragments (`east_metric`, `west_metric`) are available.
- Use `inspect` after each critical step to confirm inventory state.

## Validation Checkpoints
- Confirm `room_boundaries` exists before calling `build_floor_slabs`
- Verify `walls_with_openings` is present before finalizing room boundaries
- Confirm `metric_mosaic` is present if calibration is required
- Use `inspect` to audit inventory state before submission
- Check `episode_completed_operations` via `inspect` to avoid reprocessing completed steps (e.g., `weld_endpoints`, `split_intersections`)
- Validate all required deliverables (`floor_slabs`, `walls_with_openings`, `metric_mosaic`) exist in `available_outputs` before `publish`


## Geometric and Structural Dependency Chain
Process operations in this sequence: stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions → cut_openings. This ensures intermediate outputs like split_axes, wall_network, and room_boundaries are available for downstream operations. Always build wall_footprints and extrude_walls before resolve_door_positions or cut_openings.

## Inventory Reuse and Redundancy Avoidance
Check starting_stock and available_outputs first. Reuse pre-existing calibrated metrics (east_metric/west_metric), assembled_plan, split_axes, and wall_solids without redundant processing. Only execute operations that produce missing dependencies to save work units and calls.


## Critical Workflow Validation

1. **Validate Tool Relevance**: Before executing any tool, confirm its output directly contributes to the target deliverable (e.g., `extrude_walls` → `wall_solids` → `walls_with_openings`).
2. **Prioritize Dependencies**: Identify all prerequisites for the target deliverable (e.g., `walls_with_openings` requires `wall_solids` and `door_positions`) and complete them first.
3. **Avoid Irreversible Processing**: Use `inspect` to verify input availability and dependency alignment before committing single-use operations.

## Error Prevention Checklist

- [ ] Confirm tool output is part of the target's dependency chain
- [ ] Verify all prerequisites for the deliverable are completed
- [ ] Use `inspect` to validate input availability before irreversible processing

## Verification Check
Before submission, execute:
- `inspect` to confirm all deliverable components are in available_outputs
- Cross-reference required artifacts with their production dependencies
- Avoid assuming intermediate outputs (like wall_network) satisfy final requirements


## Learning objective

## Best Practices
### Prioritize Structural Foundations
Always begin with `build_floor_slabs` and `build_wall_footprints` to establish a stable base before adding details like openings or calibrations.

### Verify Inventory Completeness
Before using `publish`, inspect the inventory with `inspect` to confirm all required deliverables (e.g., `floor_slabs`, `walls_with_openings`) are present and complete.

### Avoid Redundant Processing
Check `episode_completed_operations` via `inspect` to confirm prior steps (e.g., `weld_endpoints`, `split_intersections`) have already run before reusing their outputs.

- [inspection guidelines](references/inspection-guidelines.md)

## File references/inspection-guidelines.md

---
name: inspection-guidelines
description: Best practices for using the inspect tool to validate inventory and dependencies.
---

# Inspection Guidelines

## When to Use Inspection
- Before executing operations with prerequisites (e.g., `build_floor_slabs` requires `room_boundaries`)
- When uncertain about available_outputs or remaining work units
- To avoid redundant processing of irrelevant artifacts

## Key Checks
1. Confirm required inputs (e.g., `room_boundaries`, `wall_network`) are present in `available_outputs`
2. Validate that all processing steps align with the target deliverable
3. Ensure no work units are wasted on non-contributory operations

