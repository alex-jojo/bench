# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Verify required_output against available_outputs before publishing. Execute tools in strict sequence: calibrate_east_sheet → calibrate_west_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs. Use inspect after calibration, axis extraction, and wall network creation to validate inventory.

Always check available_outputs before processing tools whose outputs are already in starting_stock. If assembled_plan exists, skip east/west sheet calibration. Prioritize sequence-based dependencies: split_intersections → weld_endpoints → trace_rooms → extrude_walls → resolve_door_positions → cut_openings → publish. Validate each step's output in inventory before proceeding. DO NOT repeat completed operations.

Check starting_stock for precomputed outputs like split_axes, wall_network, and assembled_plan. Use inspect to confirm all required artifacts (e.g., door_positions, floor_slabs, assembled_plan) are present before submission.



## Workflow Patterns
- Always start with `inspect` to confirm inventory
- Follow exact tool order: `calibrate_east_sheet` → `calibrate_west_sheet` → `stitch_sheets`
- Reuse `assembled_plan` before `resolve_door_positions`

### Verification
- After `extrude_walls`, check `wall_solids`
- Before `cut_openings`, confirm `wall_axes` exists

### Error Prevention
- Do not repeat already completed tools
- Use `inspect` after every operation

- [workflow-patterns](references/workflow-patterns.md)


## File references/workflow-patterns.md

---
name: workflow-patterns
description: Detailed sequences for dependency workflows
---

### Key Patterns
1. Always start with `inspect` to confirm inventory
2. Follow exact tool order: `calibrate_east_sheet` → `calibrate_west_sheet` → `stitch_sheets`
3. Reuse `assembled_plan` before `resolve_door_positions`

### Verification
- After `extrude_walls`, check `wall_solids`
- Before `cut_openings`, confirm `wall_axes` exists

### Error Prevention
- Do not repeat already completed tools
- Use `inspect` after every operation

