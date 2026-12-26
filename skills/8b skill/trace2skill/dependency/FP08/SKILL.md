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
1. **Structural foundations first**: Execute `weld_endpoints` → `extrude_walls` → `cut_openings` before floor slabs
2. **Calibration reuse**: Use `assembled_plan`/`metric_mosaic` from starting_stock; avoid redundant calibrations
3. **Dependency chains**: Follow exact sequences (e.g., `build_floor_slabs` → `extrude_walls` → `resolve_door_positions` → `cut_openings`)
4. **Inventory verification**: Use `inspect` after every operation to confirm required outputs (e.g., `walls_with_openings`, `door_positions`) before critical steps
5. **Pre-submission validation**: Ensure `walls_with_openings` is explicitly in inventory before calling `publish`


## New Section

## Critical Validation Checkpoints
1. Confirm prerequisite outputs exist in inventory before executing final steps
2. Verify tool outputs match deliverable requirements
3. Adhere to proven processing sequences (e.g., `build_floor_slabs` → `extrude_walls` → `resolve_door_positions` → `cut_openings`)
4. Trace dependencies backward from target outputs to starting_stock
5. Always inspect inventory with `inspect` before critical steps
6. For `publish`, ensure `door_positions` is generated via `resolve_door_positions`


- See [references/dependency-checks.md](references/dependency-checks.md) for detailed validation patterns
- See [references/dependency-patterns.md](references/dependency-patterns.md) for structural prioritization and calibration reuse

## File references/dependency-checks.md

## Dependency Validation Checklist
1. Always inspect inventory with `inspect` before critical steps
2. Confirm all outputs in the task's required deliverable are present
3. Trace dependencies backward from the target output to starting_stock
4. For `publish`, ensure `door_positions` is generated via `resolve_door_positions`
5. Never skip steps in the output chain

## File references/dependency-patterns.md

## Dependency Management Patterns

### Structural Foundation First
- `weld_endpoints` → `extrude_walls` → `cut_openings`
- Always complete wall solids before adding floors or functional elements

### Calibration Reuse
- Use `assembled_plan` and `metric_mosaic` from starting_stock
- Avoid recalibrating aligned fragments (e.g., `calibrate_east_sheet` if `stitch_sheets` already executed)

### Inventory Tracking
- Inspect after every operation: `inspect` → validate outputs before proceeding
- Maintain a checklist of required artifacts (e.g., `room_boundaries`, `door_positions`) for final submission

