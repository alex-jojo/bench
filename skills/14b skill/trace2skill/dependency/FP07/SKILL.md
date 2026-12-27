# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Starting Stock Verification
Always verify initial availability of:
- `assembled_plan` (from stitching)
- `east_metric`, `west_metric`
- `wall_axes`, `source_sheets`
Avoid reusing outputs already present in starting_stock.

## Critical Processing Sequence for Floor Slabs
Follow the exact processing sequence: split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs to generate floor_slabs from plan data.

## Inventory Validation Rules
Always use the inspect tool before submission to verify:
- All required outputs are in available_outputs
- No processing steps are missing from the dependency chain
- Starting_stock artifacts are properly leveraged before recomputing


## Submission Validation

Before using 'publish':
- Check inventory contains all target components (e.g., floor_slabs, walls_with_openings).
- Confirm no processing steps are missing from required production chains.
- Use 'inspect' to validate inventory completeness.
- Never assume partial progress equals deliverable readiness.

## Critical Processing Order
1. Execute `stitch_sheets` first to combine fragments into `assembled_plan`
2. Derive `room_boundaries` via `trace_rooms` before generating `floor_slabs`
3. Confirm all required outputs in available_outputs before calling `publish`

## Inventory Validation Checkpoints
Before each step, confirm required inputs are in confirmed inventory. Use `inspect` to verify final submission readiness.


## Critical Processing Dependencies

1. **Verify Output Dependencies**: Cross-check deliverables against tool 'produces' fields. Example: 'floor_slabs' requires 'room_boundaries' (from trace_rooms) and 'wall_solids' (from extrude_walls).
2. **Validate Processing Order**: Ensure logical sequences (e.g., trace_rooms → build_floor_slabs, extrude_walls → resolve_door_positions → cut_openings → walls_with_openings).
3. **Confirm Inventory Completeness**: Use 'inspect' before 'publish' to verify all required outputs (e.g., floor_slabs, walls_with_openings) are present in available_outputs.

## Workflow Validation Checkpoints

- Before invoking tools, confirm prerequisites are in inventory (e.g., room_boundaries for build_floor_slabs).
- After processing, use 'inspect' to audit available_outputs against deliverable requirements.
- Follow dependency chains: walls_with_openings requires wall_solids (extrude_walls) + door_positions (resolve_door_positions → cut_openings).
- Refer to [references/dependency-chains.md](references/dependency-chains.md) for full processing sequences.


## File references/dependency-chains.md

---
name: dependency-chains
description: Required processing sequences for common outputs
---

# Dependency Chains Reference

## walls_with_openings
**Required prerequisites:**
1. `extrude_walls` → produces wall_solids
2. `resolve_door_positions` → produces door_positions
3. `cut_openings` → combines wall_solids + door_positions → produces walls_with_openings

## metric_mosaic
**Required prerequisites:**
1. `stitch_sheets` → produces assembled_plan
2. `calibrate_east_sheet` → produces east_metric
3. `calibrate_west_sheet` → produces west_metric
4. `calibrate_mosaic` → combines assembled_plan + east_metric + west_metric → produces metric_mosaic

## floor_slabs
**Required prerequisites:**
1. `trace_rooms` → produces room_boundaries
2. `build_floor_slabs` → uses room_boundaries → produces floor_slabs

