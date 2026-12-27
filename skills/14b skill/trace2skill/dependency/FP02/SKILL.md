# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Starting Stock Optimization
Always check initial available_outputs for preprocessed items like `assembled_plan`, `door_positions`, `split_axes`, and `wall_network`. Reuse these without recalibration to avoid redundant work units.

## Dependency Validation Rules
- Confirm each intermediate output (e.g., `split_axes`, `wall_network`) appears in available_outputs before proceeding
- Avoid redundant processing: skip `stitch_sheets`/`split_intersections` if starting_stock contains these outputs
- Never proceed without validated artifacts; use `inspect` after every step


## Inventory Verification Protocol

Before using `publish`:
1. Call `inspect` to read available_outputs
2. Cross-check against deliverable requirements (e.g., floor_slabs, walls_with_openings)
3. Confirm all dependencies (e.g., wall_network, door_positions) are present
4. Only submit when inventory matches deliverable requirements

## Error Prevention Checklist

- [ ] After tracing rooms, explicitly check if `build_floor_slabs` is required
- [ ] Before submission, use `inspect` to validate all required outputs exist in inventory
- [ ] Never assume intermediate steps generate final deliverables automatically


## Core Processing Sequence
Follow this validated order for floor-plan models:
1. `build_wall_footprints` → 2. `extrude_walls` → 3. `resolve_door_positions` → 4. `cut_openings` → 5. `trace_rooms` → 6. `build_floor_slabs`

## Critical Workflow Validation
1. **Verify Required Output Generation**
   - Confirm all deliverables are explicitly generated through dedicated processing tools (e.g., `build_floor_slabs` for floor_slabs). Assume no implicit generation.

2. **Dependency Chain Verification**
   - Map required outputs to their generating tools (e.g., `resolve_door_positions` → door_positions). Follow explicit chains: walls_with_openings requires extrude_walls (needs wall_network) and cut_openings (needs door_positions).

3. **Inventory-Driven Planning**
   - Backward-map from deliverables to mandatory steps. For example, if floor_slabs is needed, ensure `build_floor_slabs` is executed.

4. **Submission Validation Protocol**
   - Use `inspect` to verify inventory completeness before `publish`. Confirm all required artifacts (floor_slabs, walls_with_openings, room_boundaries, metric_mosaic if needed) are present in available_outputs.

- [Dependency Patterns for Deliverables](references/dependency-patterns.md)

- [Workflow Dependency Checklist](references/workflow-dependency-checklist.md)

- [Structural Component Workflow](references/workflow-patterns.md)


## File references/dependency-patterns.md

---
name: dependency-patterns
description: Common workflow chains for deliverables
---

# Dependency Patterns for Deliverables

## walls_with_openings
**Required chain**:
1. `build_wall_footprints` → `wall_footprints`
2. `extract_wall_axes` → `wall_axes`
3. `split_intersections` → `split_axes`
4. `weld_endpoints` → `wall_network`
5. `extrude_walls` → `wall_solids`
6. `resolve_door_positions` → `door_positions`
7. `cut_openings` → `walls_with_openings`

**Validation**: Use `inspect` after steps 1-3 to confirm intermediate outputs before proceeding.

## File references/workflow-dependency-checklist.md

---
name: workflow-dependency-checklist
description: Artifact dependency chains for common deliverables
---

# Workflow Dependency Checklist

## complete_model Requirements
- **floor_slabs** (from `build_floor_slabs`)
- **walls_with_openings** (requires: `extrude_walls` → `wall_solids`, `cut_openings` → `door_positions`)
- **room_boundaries** (from `trace_rooms`)
- **metric_mosaic** (requires: `stitch_sheets` → `assembled_plan`, `calibrate_mosaic`)

## Validation Sequence
1. Run `inspect` after each major step (e.g., after wall_network, door_positions)
2. Confirm all dependencies in the chain are completed before proceeding
3. Final `inspect` before `publish` to verify full inventory completeness

## File references/workflow-patterns.md

---
name: structural-workflow
description: Standard processing sequence for floor and wall components
---

# Structural Component Workflow

## Required Sequence
1. **build_wall_footprints** - Defines wall boundaries
2. **extrude_walls** - Generates full-height wall solids
3. **resolve_door_positions** - Maps openings to model coordinates
4. **cut_openings** - Creates door/window cutouts in walls
5. **trace_rooms** - Identifies enclosed rooms and boundaries
6. **build_floor_slabs** - Creates base floor geometry

## Validation Checkpoints
- After step 2: Confirm `wall_solids` in available_outputs
- After step 4: Confirm `walls_with_openings` in available_outputs
- After step 5: Confirm `room_boundaries` in available_outputs
- Before `publish`: Use `inspect` to verify all required artifacts are present

