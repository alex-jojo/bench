# Room Floor Slab Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for enclosed rooms by leveraging pre-prepared plan data (assembled_plan, split_axes, wall_network) and executing task-specific final steps.

## Possible Strategies
1. Verify plan data completeness by checking for room_boundaries (required for floor slab generation)
2. Execute floor slab generation using build_floor_slabs
3. Confirm output readiness before submission
4. Submit deliverable via publish tool

## Retrieved Lessons
- **dependency-fp01-r02**: Room Floor Slab Workflow requires room_boundaries as prerequisite for floor_slabs generation
- **plan-preparation-workflow**: Foundational plan data (assembled_plan, split_axes, wall_network) must be validated before proceeding
- **dependency-fp01-r20**: Room Floor Slab Delivery Workflow confirms need to verify room_boundaries before executing build_floor_slabs

## Execution Checklist
1. [Inspect] Confirm presence of room_boundaries in inventory (if missing, execute plan-preparation-workflow to generate them)
2. Execute `build_floor_slabs` using room_boundaries as input
3. Verify `floor_slabs` appears in confirmed inventory
4. Use `publish` tool only when all required artifacts (floor_slabs) are present

## Cautions
- Ensure no prior processing attempts have voided the order (check for repeated operations)
- Verify work units (12 available) can cover operations (build_floor_slabs costs 1 work unit)
- Confirm room_boundaries are valid before executing floor slab generation
- Do not reuse plan-preparation-workflow if all required outputs (assembled_plan, split_axes, wall_network, room_boundaries) already exist

Current observations and environment feedback always override this skill.