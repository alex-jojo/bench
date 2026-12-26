# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Explicitly verify all deliverable components against the inventory using the inspect tool before attempting publication. Systematically map required outputs to their prerequisite operations to avoid omissions.

## Submission Validation
Before calling 'publish', execute:
1. `inspect` to confirm all required artifacts (e.g., 'door_positions') are in available_outputs
2. Cross-check tool dependencies against the work order's target requirements
3. Confirm required output: door_positions requires resolve_door_positions
4. Confirm required output: metric_mosaic requires calibrate_east_sheet → calibrate_west_sheet → stitch_sheets → calibrate_mosaic

See [references/dependency-patterns.md](references/dependency-patterns.md) for examples of output dependency chains.

## Validation Checkpoints
- Before cut_openings: Confirm wall_solids exists in available_outputs
- Before publish: Verify walls_with_openings is present and all dependencies are complete
- Use inspect to read episode_completed_operations and cross-check against required processing chain

## Error Prevention Rules
- DO NOT execute operations that produce outputs not required for the final deliverable
- DO NOT submit until inspect confirms all prerequisites are met
- Always process in dependency order: extrude_walls → resolve_door_positions → cut_openings
- Use `inspect` before each step to confirm required inputs exist in available_outputs
- Map output dependencies: walls_with_openings ← wall_solids ← wall_network ← wall_axes
- Verify wall_solids existence before attempting room tracing

## Critical Workflow Steps
1. Cross-check the target deliverable against the inventory using `inspect`
2. Map each required output (e.g., floor_slabs, walls_with_openings) to its prerequisite operation
3. Prioritize inventory completeness over operational efficiency before submission
4. Use `publish` only when all artifacts are confirmed in the inventory
5. Always generate wall_solids via extrude_walls before using cut_openings
6. Skip non-essential steps like trace_rooms or build_floor_slabs when they don't contribute to the target deliverable
7. Verify required outputs: Use the `inspect` tool to confirm all deliverables (e.g., `floor_slabs`, `room_boundaries`) exist in available_outputs before calling `publish`
8. Follow dependency chains: Execute `trace_rooms` → `room_boundaries` → `build_floor_slabs` to ensure prerequisites are met
9. Track inventory state: After each operation, check available_outputs to identify missing dependencies (e.g., wall_axes → split_axes → wall_network)


## New Section

## Key Strategies from Success Records

### Assemble Fragments Early
Use `stitch_sheets` to create an `assembled_plan` before extracting wall axes, ensuring a unified reference frame for downstream operations like `split_intersections` and `weld_endpoints`.

### Process Geometric Elements Sequentially
Follow this strict order: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints`. This ensures structural integrity and accurate room boundary detection.

### Validate Output Dependencies
Before submission, confirm required artifacts exist in inventory. For example, verify `floor_slabs` is present by ensuring `room_boundaries` has been generated via `trace_rooms`.

### Prioritize Foundational Processing
Execute `split_intersections` and `weld_endpoints` before constructing wall footprints or extruding walls to ensure geometric integrity.

### Contextual Preprocessing
Run `trace_rooms` to define room boundaries before using `resolve_door_positions` to align openings with spatial enclosures.

### Inventory Validation
Confirm `walls_with_openings` appears in available_outputs before calling `publish`. Use the `inspect` tool to validate inventory completeness.

### Leverage Starting Stock
Check `starting_stock` first for pre-existing components like `wall_footprints` and `wall_network`. Reuse these directly to avoid redundant processing.

### Reuse Pre-Calibrated Data
Use existing `assembled_plan`, `east_metric`, and `west_metric` from `starting_stock` unless recalibration is explicitly required.

### Validation Checkpoints
1. After `extract_wall_axes`, verify `split_axes` production
2. Before `cut_openings`, confirm `wall_network` completeness
3. Final inspection must include all deliverable components (e.g., `door_positions`, `floor_slabs`, `walls_with_openings`)

## New Section

## Prioritize Structural Dependencies
Process geometric foundations first:
1. Use `split_intersections` and `weld_endpoints` to stabilize wall networks
2. Build `wall_footprints` before deriving room boundaries
3. Ensure floor slabs have accurate spatial references by completing structural elements first
4. Execute `weld_endpoints` → `wall_network` before positional operations like `trace_rooms` or `resolve_door_positions`

## New Section

## Leverage Existing Inventory
Optimize processing by reusing confirmed outputs:
- Skip `calibrate_east_sheet`/`calibrate_west_sheet` if `assembled_plan` and `metric_mosaic` exist
- Reuse `wall_solids`, `door_positions`, and `assembled_plan` from starting_stock
- Verify inventory completeness with `inspect` before initiating new operations

## Validation Checkpoints

## Validation Checkpoints
Before submission:
1. Confirm all required artifacts (e.g., `floor_slabs`, `walls_with_openings`) are in `available_outputs`
2. Cross-reference `episode_completed_operations` with deliverable dependencies
3. Use `inspect` to audit inventory and validate spatial coherence
4. Skip unnecessary steps (e.g., `extrude_walls` if `wall_solids` already exist)

## Submission Protocol

- [workflow-patterns](references/workflow-patterns.md)

## Submission Protocol
Finalize work orders efficiently:
- Call `publish` immediately when all deliverable prerequisites are confirmed
- Avoid redundant processing by aligning with `starting_stock`
- Validate final inventory completeness with `available_outputs` before submission

## File references/dependency-patterns.md

---
name: dependency-patterns
description: Examples of output dependency chains for common work orders
---
# Dependency patterns for workflow validation

## Required output: door_positions
**Dependency chain:**
1. `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions`

## Required output: metric_mosaic
**Dependency chain:**
1. `calibrate_east_sheet` → `calibrate_west_sheet` → `stitch_sheets` → `calibrate_mosaic`

## Required output: floor_slabs
**Dependency chain:**
1. `trace_rooms` → `room_boundaries` → `build_floor_slabs`

## Validation workflow
1. Use `inspect` to confirm all intermediate outputs in the chain are present
2. Only call `publish` when final output matches the work order target

## File references/workflow-patterns.md

---
name: workflow-patterns
description: Critical processing chains for common deliverables
---

# Workflow Patterns Reference

## Door Positioning Chain
To produce `door_positions`:
1. `build_wall_footprints` → `extrude_walls` (produces `wall_solids`)
2. `resolve_door_positions` (requires `wall_solids`)
3. `cut_openings` (produces `walls_with_openings`)

## Calibration Chain
To produce `metric_mosaic`:
1. `stitch_sheets` (produces `assembled_plan`)
2. `calibrate_east_sheet` + `calibrate_west_sheet` (produces `east_metric`/`west_metric`)
3. `calibrate_mosaic` (requires `assembled_plan` + metrics)

## Floor Slab Chain
To produce `floor_slabs`:
1. `trace_rooms` (produces `room_boundaries`)
2. `build_floor_slabs` (requires `room_boundaries`)

