---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

**Critical Rules:**
1. **Door Positioning Dependency:** `resolve_door_positions` requires both `split_axes` (from `split_intersections`) and `wall_network` (from `weld_endpoints`) to be explicitly present in inventory. These preprocessing steps must complete before resolving door positions.

2. **Floor Slab Prerequisites:** `build_floor_slabs` depends on `room_boundaries`, which requires full wall-axis processing (`extract_wall_axes → split_intersections → weld_endpoints`) and room boundary tracing (`trace_rooms`). Confirm `room_boundaries` in inventory before executing `build_floor_slabs`.

3. **Wall Openings Sequence:** To produce `walls_with_openings`, execute `cut_openings` only after both `extrude_walls` (generating `wall_solids`) and `resolve_door_positions` (generating `door_positions`), in that specific order.

4. **Pre-Publication Validation:** Before invoking `publish`, explicitly confirm all deliverable components (e.g., `floor_slabs`, `walls_with_openings`) are present in confirmed inventory, even if not listed in `starting_stock`. Assume nothing is implicitly available.

**Processing Constraints:**
- Reuse only confirmed inventory items listed in `available_outputs`.
- Never repeat completed operations or assume prerequisites from `starting_stock` without explicit validation.
- Sequential dependencies (e.g., `split_intersections → weld_endpoints → trace_rooms`) must be strictly observed.