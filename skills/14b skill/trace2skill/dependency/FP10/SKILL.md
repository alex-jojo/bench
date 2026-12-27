# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Critical Processing Requirements
1. Execute `cut_openings` only after `extrude_walls` (produces wall_solids) and `resolve_door_positions` (produces door_positions) to generate walls_with_openings
2. Verify available_outputs contains all deliverable components (e.g., floor_slabs, walls_with_openings) before using `publish`
3. Skip operations unrelated to the target deliverable (e.g., build_floor_slabs for walls_with_openings tasks)
4. Use `inspect` to validate inventory completeness before submission

## Structural Assembly Workflow
1. Prioritize foundations first: Use `trace_rooms` → `build_floor_slabs` to establish structural base.
2. Construct walls: `build_wall_footprints` → `extrude_walls` to generate `wall_solids`.
3. Add functional details: `resolve_door_positions` → `cut_openings` to produce `walls_with_openings`.
4. Final validation: Confirm `floor_slabs` and `walls_with_openings` are in available_outputs.

## Starting Stock Optimization
- Check starting_stock for pre-assembled components: `assembled_plan`, `split_axes`, `wall_network`, `metric_mosaic`
- Skip calibration/stitching steps if these components are already present
- Prioritize workflows using direct starting_stock artifacts over redundant processing


## Processing Dependency Mapping

Map deliverable requirements to processing chains:
- "walls with door openings" → extrude_walls → resolve_door_positions → cut_openings
- "assembled plan" → stitch_sheets → calibrate_east_sheet → calibrate_west_sheet → calibrate_mosaic
- "room boundaries" → trace_rooms → split_intersections → weld_endpoints

## Critical Processing Sequencing

1. **Wall Openings Dependency**: Always execute `cut_openings` after `extrude_walls` and `resolve_door_positions` to create walls_with_openings.
2. **Inventory Validation**: Use `inspect` after key operations (e.g., `extrude_walls`, `cut_openings`) to confirm required artifacts are present before submission.
3. **Submission Check**: Only use `publish` when `walls_with_openings` is explicitly in the confirmed inventory.

## Workflow Validation Checkpoints

- After `resolve_door_positions`, verify `door_positions` exists but do not assume walls are modified.
- After `extrude_walls`, confirm `wall_solids` is present but check for `walls_with_openings` only after `cut_openings`.
- Before `publish`, use `inspect` to validate all deliverable components match the target requirements.

## Deliverable Verification

Always execute `inspect` before `publish` to confirm presence of all required outputs. For "complete_model", verify: floor_slabs, walls_with_openings, and any other specified components. Use the confirmed inventory to determine missing processing steps.

- [workflow-patterns](references/workflow-patterns.md)

## File references/workflow-patterns.md

# Workflow Patterns

## Validation Examples
- For "walls_with_openings": Ensure `extrude_walls` → `resolve_door_positions` → `cut_openings` sequence is completed.
- For "assembled plan": Confirm `stitch_sheets` is followed by calibration steps.

## Common Pitfalls
- Assuming `wall_footprints` equals `wall_solids`
- Skipping `inspect` before `publish` leading to incomplete deliverables

