# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Reference Materials

For detailed processing sequences and validation patterns, see: [references/workflow-patterns.md](references/workflow-patterns.md)


## Inventory Validation & Submission Requirements

### Pre-Submission Checkpoints
1. Execute `inspect` before `publish` to verify:
   - All deliverable components (`floor_slabs`, `walls_with_openings`) are present in inventory
   - Critical dependencies satisfied (e.g., `wall_solids` precedes `resolve_door_positions`)

### Starting Stock Optimization
Check initial `starting_stock` for pre-supplied outputs like `assembled_plan`, `room_boundaries`, and `wall_network`. Skip calibration/stitching steps if these are already present. If `assembled_plan` and `metric_mosaic` exist, bypass `calibrate_*` operations.

### Submission Protocol
Only use `publish` when:
- `walls_with_openings` is explicitly listed in `available_outputs`
- `floor_slabs` exists in starting_stock or was generated via `build_floor_slabs`
- All dependencies (e.g., `door_positions` for `cut_openings`) are confirmed


## Critical Workflow Sequences

Follow this validated order:
1. `build_wall_footprints` → `extrude_walls` (generates `wall_solids`)
2. `trace_rooms` (uses `wall_solids` to produce `room_boundaries`)
3. `build_floor_slabs` (depends on `room_boundaries`)
4. `resolve_door_positions` → `cut_openings` (modifies `wall_solids` into `walls_with_openings`)
5. `publish` only when all artifacts are confirmed in inventory.

### Dependency Mapping
- `floor_slabs` requires `room_boundaries` (from `trace_rooms`)
- `walls_with_openings` requires sequence: `wall_footprints` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`
- `door_positions` must precede `cut_openings`


## File references/workflow-patterns.md

---
name: workflow-patterns
description: Detailed processing sequences for common deliverables
---

# Workflow Patterns for Common Deliverables

## Walls with Openings (walls_with_openings)
**Required Sequence**:
1. `build_wall_footprints` → produces wall_footprints
2. `extract_wall_axes` → produces wall_axes
3. `split_intersections` → produces split_axes
4. `weld_endpoints` → produces wall_network
5. **Critical Step**: `extrude_walls` → produces wall_solids (required for cut_openings)
6. `resolve_door_positions` → produces door_positions
7. `cut_openings` → produces walls_with_openings

**Validation Check**: Confirm wall_solids exists in available_outputs before executing resolve_door_positions. Use `inspect` to verify this.

## Floor Slabs (floor_slabs)
**Dependency Chain**:
- Requires `room_boundaries` (produced by trace_rooms)
- Generated via `build_floor_slabs` after room boundaries are established

