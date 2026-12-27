# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



## New Section

## Dependency Validation Checklist
1. Always inspect initial inventory
2. Confirm required_output matches final artifact
3. Validate processing chain completeness
4. Check for missing intermediate outputs
5. Ensure all dependencies are satisfied before submission
See [workflow-patterns.md](references/workflow-patterns.md) for detailed pattern examples

## Input Verification
- Verify `assembled_plan` and `metric_mosaic` exist before calibrating
- Check inventory for prerequisites like `walls_with_openings` before `resolve_door_positions`
- Avoid non-essential steps like `split_intersections` or `weld_endpoints` unless directly needed

## Validation Checkpoints
- Confirm `wall_network` exists before wall modifications
- Ensure `room_boundaries`, `door_positions`, and `walls_with_openings` are present before final submission
## Critical Workflow Requirements
1. **Mandatory Steps**: Build floor slabs (`build_floor_slabs`), extrude walls (`extrude_walls` → `cut_openings` → `resolve_door_positions`), and verify all required outputs
2. **Dependency Validation**: Cross-check required_output against available_outputs; trace from starting_stock to deliverable through valid tool dependencies
3. **Inventory Verification**: Use `inspect` after each major step (e.g., wall_solids, walls_with_openings) and before `publish`
4. **Forbidden Actions**: Do not skip `extrude_walls` for walls_with_openings, use `split_intersections`/`weld_endpoints` without explicit need, or assume implicit dependencies
5. **Processing Sequence**: Follow `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings`
6. **Reference Guide**: See [Workflow Patterns](references/workflow-patterns.md) for detailed critical workflows


## File references/workflow-patterns.md

---
name: workflow-patterns
description: Detailed patterns for critical workflows like walls_with_openings and room tracing
---

## Walls with Openings Workflow
1. `extrude_walls` → 2. `cut_openings` → 3. `resolve_door_positions`

## Floor Slabs Workflow
1. `weld_endpoints` → 2. `build_wall_footprints` → 3. `extrude_walls` → 4. `trace_rooms` → 5. `build_floor_slabs`

## Room Tracing Requirements
- Requires `wall_solids` and `wall_network`
- Must precede `build_floor_slabs`

## Common Pitfalls
- Never use `split_intersections` or `weld_endpoints` unless directly needed
- Always validate inventory with `inspect` before submission

