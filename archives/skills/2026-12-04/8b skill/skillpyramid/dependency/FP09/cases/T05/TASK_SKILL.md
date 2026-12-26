# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by extruding walls, resolving door positions, and cutting openings from wall solids.

## Possible Strategies
1. **Verify Prerequisites**: Confirm `wall_network` and `door_positions` are available. If missing, generate them using `weld_endpoints` and `resolve_door_positions`.
2. **Extrude Walls**: Convert `wall_network` into `wall_solids` for opening cuts.
3. **Cut Openings**: Use `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.

## Retrieved Lessons
- **Prerequisite Handling**: If `wall_network` is missing, use `weld_endpoints` on `wall_axes` (from starting_stock) to create it.
- **Door Positioning**: `resolve_door_positions` is required if `door_positions` is not pre-existing. This step may use `assembled_plan` or `wall_network` as input.
- **Workflow Order**: Extrude walls before cutting openings to ensure valid `wall_solids` input.

## Execution Checklist
- **Step 1: Inspect Inventory**  
  Use `inspect` to confirm `wall_network` and `door_positions` are present. If missing:
  - Run `weld_endpoints` on `wall_axes` (from starting_stock) to generate `wall_network`.
  - Execute `resolve_door_positions` to create `door_positions` (input may derive from `assembled_plan`).

- **Step 2: Extrude Walls**  
  Call `extrude_walls` with `wall_network` to produce `wall_solids`.  
  *Work Units Used: 1*

- **Step 3: Cut Openings**  
  Use `cut_openings` with `wall_solids` and `door_positions` to generate `walls_with_openings`.  
  *Work Units Used: 1*

- **Step 4: Submit Deliverable**  
  Once `walls_with_openings` is confirmed in `available_outputs`, use `publish` to finalize the task.  
  *Work Units Used: 0*

## Cautions
- **Missing Prerequisites**: If `wall_network` or `door_positions` are absent, the workflow fails. Ensure all dependencies are resolved before proceeding.
- **Work Unit Limits**: This workflow consumes 2 work units (extrusion + cutting). With 12 available, this leaves 10 units for contingencies.
- **Tool Reuse**: Avoid repeating steps like `weld_endpoints` or `resolve_door_positions` once outputs are confirmed.
- **Order Sensitivity**: Extrusion must precede cutting to ensure valid `wall_solids` input for `cut_openings`.

Current observations and environment feedback always override this skill.