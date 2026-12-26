# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always:
1. Use `inspect` to verify all required inputs are present before processing
2. Follow strict sequence: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`
3. Validate workflows against target requirements to ensure all predecessors are completed
4. Trace dependency chains to required outputs before submission
5. Verify all outputs in available_outputs match deliverable requirements, especially critical artifacts like `walls_with_openings` and `floor_slabs`
6. Execute tools in sequence that produces required outputs, even if intermediate steps seem unrelated
7. Inspect inventory after each major operation and before submission
8. Generate all required outputs (e.g., `door_positions`) explicitly using their designated tools
9. Never submit without confirming required processing steps like `cut_openings` were executed

## Processing Strategy

1. **Dependency Order**: Verify prerequisites (e.g., wall_axes → split_axes → wall_network) before using tools like resolve_door_positions.
2. **Reuse Artifacts**: Prioritize starting_stock items (e.g., assembled_plan) over redundant steps like extrude_walls/cut_openings.
3. **Calibration First**: Run calibrate_mosaic before spatial operations to ensure coordinate consistency.

- [Workflow Patterns](references/workflow-patterns.md)

## Key Workflows

1. **Leverage starting_stock**: Use all initial outputs as foundational inputs.
2. **Sequential Processing**: Build geometric relationships progressively (axes → network → solids → openings).
3. **Inventory Verification**: Confirm required inputs are available before processing.

## Critical Workflow Steps

### Establish Spatial Framework First
1. Begin with `trace_rooms` to identify room boundaries and spatial relationships.
2. Use `room_boundaries` as foundation for all operations.

### Build Components in Logical Sequence
1. Construct floors and walls: `build_floor_slabs` → `build_wall_footprints` → `extrude_walls`.
2. Resolve door positions independently using `resolve_door_positions` before cutting openings.


## Core Workflow Checklist

1. Confirm wall_network exists before tracing rooms
2. Build floor slabs immediately after room boundaries
3. Use assembled_plan/metric_mosaic instead of recalibrating
4. Never repeat completed processing steps
5. Submit only when all deliverable artifacts are confirmed

## Workflow Principles
1. **Dependency order**: Prioritize foundational operations (e.g., extrude walls before cutting openings)
2. **Inventory reuse**: Reuse available outputs from starting_stock and intermediate results
3. **Inventory verification**: Confirm all required artifacts (e.g., walls_with_openings) are present before submission

## Error Prevention
- Never execute processing with missing inputs
- Avoid recalculating outputs already in inventory
- Always inspect inventory state before critical operations

🔗 [Dependency Validation Protocol](references/dependency-validation.md) - Required for critical operations

## File references/dependency-validation.md

## Dependency Validation Protocol
- Cross-check starting_stock with target deliverable requirements
- Verify all inputs for each tool are in confirmed inventory
- Use inspect() to validate state before critical operations
- Flag missing dependencies before processing
- Avoid speculative processing without confirmed inputs

## File references/workflow-patterns.md

## Common Workflow Patterns

### Wall Processing
1. `build_wall_footprints`
2. `extrude_walls`
3. `resolve_door_positions`
4. `cut_openings`

### Calibration Sequence
1. `calibrate_east_sheet`
2. `calibrate_west_sheet`
3. `stitch_sheets`
4. `calibrate_mosaic`

### Validation Checks
Always use `inspect` after:
- Starting stock analysis
- Major processing steps
- Before submission

