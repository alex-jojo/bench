# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Critical Processing Chains and Validation

1. **Wall Processing Dependency Chain**:
   - `build_wall_footprints` → `extrude_walls` (produces wall_solids) → `resolve_door_positions` → `cut_openings` (produces walls_with_openings)
   - Always verify this chain is fully executed for deliverables requiring physical wall openings

2. **Inventory Verification Requirement**:
   - Use `inspect` before `publish` to confirm presence of:
     - `walls_with_openings` for complete_model deliverables
     - All room components from `floor_slabs` and `room_boundaries`

3. **Semantic Tool Output Understanding**:
   - `door_positions` (model coordinates) ≠ `walls_with_openings` (physical openings)
   - Map deliverable requirements to specific tool outputs explicitly

4. **Topological Processing Order**:
   - Follow this sequence: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions` → `cut_openings`
   - Ensure wall_network is complete before room boundary identification
   - Verify door_positions depend on finalized wall_network and room_boundaries


## Inventory Verification and Reuse Strategy

1. **Inspect Initial Inventory**:
   - Check starting_stock for pre-processed components (assembled_plan, split_axes, room_boundaries)
   - Reuse these artifacts without reprocessing unless explicitly required by the current task
   - Avoid redundant operations like recalibrating east/west sheets if metrics already exist

2. **Inventory Check Before Submission**:
   - Always use the inspect tool to validate that all required artifacts (e.g., `walls_with_openings`, `floor_slabs`, `metric_mosaic`) are present in available_outputs before calling `publish`
   - Never assume completeness based on partial workflow progress


## Submission Validation Protocol

Before calling `publish`:
1. Confirm all required deliverables (e.g., `walls_with_openings`, `floor_slabs`, `metric_mosaic`) are in available_outputs
2. Use `inspect` to verify inventory completeness
3. Ensure no pending operations with missing dependencies
4. Only submit when all dependencies are explicitly satisfied per task rules


## References

For detailed dependency chains, see [references/dependency-mapping.md](references/dependency-mapping.md). For workflow patterns and failure modes, see [references/workflow-patterns.md](references/workflow-patterns.md).

## File references/dependency-mapping.md

---
name: dependency-mapping
description: Common processing chains for deliverables
---

# Dependency Mapping Guide

## walls_with_openings
**Required chain**:
1. `extrude_walls` → produces `wall_solids`
2. `resolve_door_positions` → produces `door_positions`
3. `cut_openings` → consumes `wall_solids` + `door_positions` → produces `walls_with_openings`

**Avoid**:
- `build_floor_slabs` (irrelevant to wall openings)
- `stitch_sheets` (unless working with mosaic deliverables)

## floor_slabs
**Required chain**:
1. `trace_rooms` → produces `room_boundaries`
2. `build_floor_slabs` → consumes `room_boundaries` → produces `floor_slabs`

## metric_mosaic
**Required chain**:
1. `stitch_sheets` → produces `assembled_plan`
2. `extract_wall_axes` → produces `wall_axes`
3. `split_intersections` → produces `split_axes`
4. `calibrate_east_sheet` + `calibrate_west_sheet` → produces `east_metric` + `west_metric`
5. `calibrate_mosaic` → consumes `assembled_plan` + `split_axes` + `east_metric` + `west_metric` → produces `metric_mosaic`

## File references/workflow-patterns.md

---
name: workflow-patterns
description: Detailed examples of correct processing sequences and common failure modes
---

# Workflow Patterns Reference

## Critical Dependency Chains

### Complete Model Deliverable Chain
1. `build_wall_footprints` → `extrude_walls` (wall_solids)  
2. `resolve_door_positions` (door_positions)  
3. `cut_openings` (walls_with_openings)  
4. `build_floor_slabs` (floor_slabs)  
5. `trace_rooms` (room_boundaries)  
6. `inspect` (validate inventory)  
7. `publish`

### Common Failure Mode: Missing Wall Processing
- **Symptom**: Deliverable rejected for missing walls_with_openings  
- **Root Cause**: Skipping `extrude_walls` or `cut_openings`  
- **Fix**: Always execute full wall processing chain before publication

## Inventory Verification Checklist
- Before `publish`, run `inspect` to confirm:
  - `walls_with_openings` exists (from cut_openings)
  - `floor_slabs` and `room_boundaries` are present
  - No missing intermediate outputs from the dependency chain

## Semantic Tool Output Clarifications
- `door_positions`: Model coordinates of openings (not physical openings)
- `walls_with_openings`: Actual wall geometry with cut openings
- `metric_mosaic`: Calibrated drawing (requires `stitch_sheets` and `calibrate_mosaic`)

