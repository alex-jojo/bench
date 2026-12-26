# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Output Verification
1. Confirm all required deliverables (e.g., 'floor_slabs', 'walls_with_openings', 'door_positions') are in available_outputs before submission
2. Prioritize tools generating deliverables first (e.g., 'build_floor_slabs', 'extrude_walls', 'resolve_door_positions')
3. Validate dependencies explicitly: extrude_walls → resolve_door_positions → cut_openings; build_floor_slabs → floor_slabs
4. Inspect inventory using the inspect tool before publish to confirm all components are present
5. Avoid irrelevant steps and ensure critical outputs like 'door_positions' are generated through required processing


## New Section

## Best Practices
- Always call `inspect` first to confirm inventory
- Resolve door positions before cutting openings to ensure accurate spatial relationships
- Confirm all required outputs are in inventory before using `publish`
- Prioritize sequential dependencies (e.g., walls before openings)
- Reuse completed outputs to minimize redundant processing
- See [workflow-patterns.md](references/workflow-patterns.md) for detailed sequential processing examples
## Calibration as Prerequisite
Always calibrate the assembled drawing (`calibrate_mosaic`) before spatial operations. This establishes a unified coordinate system.

## Sequential Axis Processing
Extract axes (`extract_wall_axes`), split intersections (`split_intersections`), then weld endpoints (`weld_endpoints`) for structural integrity.

## Critical Processing Order
1. Split axes → weld endpoints → trace rooms → build wall footprints → extrude walls → resolve door positions → cut openings
2. Use `assembled_plan` and `metric_mosaic` from starting stock

## Workflow Execution
- Establish prerequisites first: wall networks → room boundaries
- Break tasks into phases for error control
- Verify inputs exist before proceeding

## Resource Management
- Reuse pre-existing outputs
- Avoid redundant calibrations/extrusions
- Execute each tool exactly once

## Final Validation
Confirm all required outputs (`floor_slabs`, `walls_with_openings`, etc.) are in inventory before `publish`.


## File references/workflow-patterns.md

## Structural Processing Pattern
1. Start with `build_wall_footprints` to establish base geometry
2. Use `extrude_walls` to create solids before `cut_openings`
3. Verify `door_positions` exists before modifying wall solids
4. Reuse `assembled_plan` and `wall_network` when available to avoid recalculating

