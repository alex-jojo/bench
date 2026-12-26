# Room Floor Slab Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms by leveraging preprocessed plan data (room boundaries) from the Plan Preparation Workflow.

## Possible Strategies
1. Reuse plan preparation workflow to obtain room boundaries
2. Build floor slabs using traced room boundaries
3. Submit via `publish` when floor_slabs are confirmed

## Retrieved Lessons
- Plan preparation workflow (plan-preparation-workflow) must be completed first to generate room boundaries
- Room boundaries are required prerequisite for `build_floor_slabs`
- Avoid repeating processing operations already completed in starting_stock
- Verify inventory state before submission to ensure all required outputs are present

## Execution Checklist
1. [inspect] Confirm current inventory contains:
   - assembled_plan (already present in starting_stock)
   - east_metric (already present in starting_stock)
   - west_metric (already present in starting_stock)
   - source_sheets (already present in starting_stock)

2. If room_boundaries are not present in inventory:
   a. [extract_wall_axes] to generate wall_axes
   b. [split_intersections] to generate split_axes
   c. [weld_endpoints] to generate wall_network
   d. [trace_rooms] to generate room_boundaries

3. [build_floor_slabs] to generate floor_slabs (required_output)

4. [inspect] Verify floor_slabs are present in inventory

5. [publish] Export deliverable and end work order

## Cautions
- Do not repeat processing operations already completed in starting_stock
- Ensure all room boundaries are traced before slab generation
- Verify inventory state before submission to avoid incomplete deliverables
- If any plan preparation steps fail, the entire workflow must be restarted
- Resource constraints (work_units and remaining_calls) may limit processing steps

Current observations and environment feedback always override this skill.