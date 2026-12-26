# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


- Explicitly cross-reference work order targets with tool-produced outputs
- Confirm all required artifacts are present in inventory before submission
- Verify prerequisites before downstream steps (e.g., `cut_openings` requires `wall_solids` and `door_positions`)
- Follow explicit tool sequences (e.g., `extrude_walls` → `resolve_door_positions` → `cut_openings`)
- Map deliverables to required tools (e.g., `resolve_door_positions` produces `door_positions`)
- Use `inspect` after major steps to validate inventory completeness
- Prioritize operations based on deliverable dependencies
- Calibrate foundational artifacts first (`calibrate_mosaic`, `calibrate_east_sheet`, `calibrate_west_sheet`)
- Process structural dependencies sequentially: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`
- Reuse pre-assembled components from starting_stock (e.g., `assembled_plan`, `wall_footprints`)
- Validate dependencies for final steps (e.g., `cut_openings` requires `door_positions` and `wall_solids`)


## Reference: Workflow Patterns
Read [references/workflow-patterns.md](references/workflow-patterns.md) for detailed operation sequences and dependency maps.


## Inventory Verification Protocol
Before publishing, use the 'inspect' tool to confirm all required artifacts are in the confirmed inventory. Never assume outputs are present without explicit verification.


## New Section

## Critical Workflow Steps

1. **Verify required outputs** using the `inspect` tool before calling `publish`.
2. **Map target requirements** to specific tool outputs (e.g., 'room floors' → `floor_slabs`).
3. **Prioritize critical dependencies** like `build_floor_slabs` when they directly contribute to the target deliverable.
4. **Validate prerequisites** for dependent steps (e.g., `cut_openings` requires `wall_solids` from `extrude_walls` and `door_positions` from `resolve_door_positions`).
5. **Follow processing order** (e.g., `build_wall_footprints` → `weld_endpoints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`).
6. **Avoid unrelated operations** like `trace_rooms` when targeting `walls_with_openings`.
7. **Check inventory** after each step using `inspect` to confirm required inputs are present.

## Workflow Validation Checkpoints

1. After completing structural elements (floor_slabs, wall_solids), verify they appear in available_outputs
2. Before publishing, confirm all required deliverable components are present in confirmed inventory
3. Use the inspect tool to audit progress and resource availability at key workflow stages
4. Prioritize structural integrity: Ensure `wall_network` is complete before building floors or openings
5. Leverage existing components: Reuse `assembled_plan` for calibrating mosaics and `split_axes` for wall network construction

## Reusing Pre-Existing Data

Leverage these stock components when available:
- wall_footprints (from starting_stock)
- wall_network (if present in inventory)
- assembled_plan (when stitching sheets is already complete)
Always check available_outputs before repeating processing operations

## File references/workflow-patterns.md

---
name: workflow-patterns
description: Detailed operation sequences for common deliverables
---

# Workflow Patterns Reference

## Producing walls_with_openings
**Required sequence:**
1. `build_wall_footprints` → `weld_endpoints` → `extrude_walls` (produces wall_solids)
2. `resolve_door_positions` (produces door_positions)
3. `cut_openings` (requires both wall_solids and door_positions)

**Critical warnings:**
- Never execute `trace_rooms` or `split_intersections` when targeting walls_with_openings
- Always use `inspect` after `weld_endpoints` to confirm wall_network is available before extruding
- If calibrating sheets, complete `stitch_sheets` → `calibrate_mosaic` before final submission

