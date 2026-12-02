# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Dependency Management
1. Prioritize core structural components: construct floor slabs, walls, and openings before specialized features
2. Process in dependency order: ensure prerequisites like wall footprints are complete before extrusion, and door positions are resolved before openings
3. Verify inventory completeness: use `inspect` to confirm all required artifacts (e.g., `walls_with_openings`, `floor_slabs`, `assembled_plan`) exist before `publish`

**Warning**: Missing dependencies will void the work order - always validate inventory before submission

## Pitfalls to Avoid
- Do not execute processing steps with missing inputs (e.g., extrude walls without wall footprints)
- Do not repeat completed operations (e.g., calibrate_mosaic after submitting the work order)
- Do not assume wall-related outputs automatically produce door positions
- Never submit without confirming `walls_with_openings`, `floor_slabs`, and `room_boundaries` in inventory

## Workflow Patterns
- **Structural Foundation First**: Run `extrude_walls` → `cut_openings` → `resolve_door_positions`
- **Assembled Plan Utilization**: Use `assembled_plan` for door positioning and room tracing
- **Reuse Policy**: Use starting_stock artifacts unless explicitly required to regenerate
- **Critical Path Prioritization**: Prioritize `extrude_walls` → `resolve_door_positions` → `cut_openings`
- **Final Room Tracing**: Only trace rooms after completing the wall network

- [Structural Element Workflow](references/workflow-patterns.md)
- [Assembled Plan Utilization](references/workflow-patterns.md)
- [Submission Validation](references/workflow-patterns.md)
- [Dependency Safety](references/workflow-patterns.md)


## New Section

## Key Workflow Principles
- **Dependency Order**: Process in input-output sequence (e.g., build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings)
- **Inventory Awareness**: Explicitly check `available_outputs` at each decision point
- **Target Focus**: Only perform operations required to generate the final deliverable
- **Calibration First**: Calibrate east/west fragments (calibrate_east_sheet, calibrate_west_sheet) before stitching (stitch_sheets)
- **Wall Network Sequence**: Extract axes (extract_wall_axes) → split intersections (split_intersections) → weld endpoints (weld_endpoints) → cut openings (cut_openings) → resolve door positions (resolve_door_positions)
- **Component Order**: Walls → Axes → Openings → Floors

## File references/workflow-patterns.md

## Structural Element Workflow
1. Generate wall_solids via `extrude_walls`.
2. Cut openings with `cut_openings` to produce `walls_with_openings`.
3. Build floor slabs with `build_floor_slabs`.
4. Verify all components exist via `inspect` before publishing.

## Assembled Plan Utilization
- Use `assembled_plan` from starting stock for:
  - Door positioning (`resolve_door_positions`)
  - Room tracing (`trace_rooms`)

## Submission Validation
- Check for:
  - `floor_slabs`
  - `walls_with_openings`
  - `room_boundaries`
  - `metric_mosaic` (if required)

## Dependency Safety
- Never reuse outputs from failed operations
- Always inspect (`inspect`) before critical steps

