# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify required outputs exist in inventory via `inspect` before submission. Confirm all deliverable components (e.g., `floor_slabs`, `walls_with_openings`, `door_positions`) are present. Follow critical sequences: `extrude_walls` → `cut_openings` → `weld_endpoints` and `build_floor_slabs` for structural completeness. Trace deliverables to their producing tools (e.g., `door_positions` requires `resolve_door_positions`). Failure penalty: Missing wall_solids, walls_with_openings, or unverified dependencies invalidates the workflow.

## Submission Checklist
Verify inventory contains: assembled_plan, door_positions, floor_slabs, room_boundaries, wall_network, wall_solids, walls_with_openings. Only then use the publish tool.

## Failure Prevention
Do not skip `weld_endpoints` or `trace_rooms`. Never submit without verifying all required outputs are present. Use `inspect` after every irreversible operation to catch missing dependencies early.


## New Section

## Structural Workflow Patterns
Mandatory steps for structural completeness:
1. Execute `build_floor_slabs` for room foundations
2. Verify all required outputs via `inspect`
3. Follow processing dependencies strictly
4. Critical sequence: `extrude_walls` → `cut_openings` → `weld_endpoints`
5. Only call `publish` when inventory matches deliverable requirements

## New Section

## Pre-Submission Validation
1. Inspect available_outputs using the `inspect` tool
2. Confirm all required deliverables (e.g., `floor_slabs`, `walls_with_openings`, `door_positions`) are present
3. Validate completion of prerequisite operations: `extrude_walls` → `cut_openings` → `build_floor_slabs`
4. Use `inspect` to confirm inventory completeness before publishing
## Critical Processing Sequence
Follow this validated order: weld_endpoints → resolve_door_positions → trace_rooms → build_floor_slabs → build_wall_footprints → extrude_walls → cut_openings. These steps produce all required artifacts in the correct dependency order.

### Critical Output Verification
Before publishing, explicitly confirm all required outputs (e.g., 'floor_slabs') are in available_outputs. Use the inspect tool to validate dependencies.

### Mandatory Processing Sequence
Extrude walls (extrude_walls) before cutting openings (cut_openings) and resolving door positions (resolve_door_positions). Verify inventory completeness after each tool use.

### Resource Optimization
Avoid unnecessary tool calls like premature calibration (calibrate_east_sheet) when starting_stock already includes required metrics.

- [workflow-patterns](references/workflow-patterns.md)


## File references/workflow-patterns.md

## Detailed Processing Patterns
### Door Position Resolution
Use `resolve_door_positions` with `wall_axes` to generate `door_positions`. Always validate output before proceeding.

### Wall Extrusion Sequence
`build_wall_footprints` → `extrude_walls` creates `wall_solids`. Ensure `wall_network` is formed via `weld_endpoints` before extrusion.

### Final Validation
Before `publish`, confirm `walls_with_openings` exists and matches the target output.

