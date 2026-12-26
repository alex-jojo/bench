# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Critical Workflow Steps
- **Foundation First**: Extrude walls → trace rooms → build floor slabs
- **Dependency Order**: Resolve door positions before cutting openings
- **Sequential Dependencies**: Execute foundational operations (e.g., walls → openings) before detail work
- **Artifact Reuse**: Leverage starting_stock and completed outputs exclusively
- **Final Validation**: Confirm all required outputs exist before submission
- **Priority Rule**: Identify and address critical missing elements (e.g., floors, walls, openings) first
- **Submission Readiness**: Only use `publish` when all deliverable artifacts are confirmed

## Validation Checklist
- Always inspect inventory before new operations
- Verify all required inputs exist in inventory
- Confirm outputs like `wall_solids` and `door_positions` are available before dependent tools
- Check `walls_with_openings` is complete before submission
- Ensure no redundant processing steps
- Validate inventory completeness before using `publish`

## Key Workflow Principles
1. **Establish metric reference early**: Calibrate `metric_mosaic` before spatial operations.
2. **Incremental wall processing**: Extract axes → split → weld → footprints → extrude walls.
3. **Prerequisite validation**: Confirm `split_axes`, `wall_axes`, and `wall_footprints` exist before dependent tools.

## Critical Dependency Checks
- Validate `wall_axes`/`split_axes` before `weld_endpoints`.
- Ensure `door_positions` depends solely on `walls_with_openings`/`metric_mosaic`.
- Trace rooms before floor slabs; verify all outputs in inventory before `publish`.

- [workflow-patterns](references/workflow-patterns.md)


## File references/workflow-patterns.md

## Dependency workflow patterns

### Prerequisite chain example:
1. `extrude_walls` → 2. `resolve_door_positions` → 3. `cut_openings`

### Validation sequence:
1. Check `wall_solids` exists
2. Confirm `door_positions` is available
3. Execute `cut_openings` only when both are present

### Submission rule:
Immediately publish after producing the target output (e.g., `walls_with_openings`) with no additional steps

## Core Processing Sequence
1. `extrude_walls` creates wall_solids
2. `resolve_door_positions` generates door_positions
3. `cut_openings` produces walls_with_openings

Avoid parallel paths: `trace_rooms` and `build_floor_slabs` should only be used if explicitly required by the deliverable.

## Dependency Pattern: Structural First
1. Always create `wall_network` before footprints
2. Trace rooms after `wall_footprints`
3. Extrude walls before cutting openings
4. Confirm all starting_stock outputs are accounted for in available_outputs

## Submission Criteria
Only use `publish` when:
- All required deliverables (e.g., `floor_slabs`) are in inventory
- No missing dependencies exist
- Final inspection confirms completeness

