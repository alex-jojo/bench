---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



**Proven Workflow Sequence**
1. Start with weld_endpoints to join coincident endpoints
2. Build wall footprints (build_wall_footprints)
3. Extrude walls to generate wall_solids (extrude_walls)
4. Trace rooms (trace_rooms)
5. Build floor slabs (build_floor_slabs)
6. Resolve door positions (resolve_door_positions)
7. Cut openings (cut_openings)
8. Publish (publish)

**Starting Stock Check**
Always verify assembled_plan, metric_mosaic, split_axes, and wall_axes from starting_stock before proceeding.

**Validation Checkpoints**
- Confirm available_outputs contains expected outputs after each critical operation
- Use inspect to verify state before proceeding
- Only publish when all required artifacts (complete_model) are confirmed in available_outputs
- Do not repeat processing operations already confirmed in starting_stock



**Critical Processing Steps**
- Always execute calibrate_mosaic before stitch_sheets for assembled_plan
- Ensure cut_openings is performed after resolve_door_positions
- Verify tool documentation for required outputs (e.g., door_positions only from resolve_door_positions)

**Forbidden Operations**
- Do not execute trace_rooms unless explicitly required for the deliverable
- Avoid repeating completed processing by checking episode_completed_operations

**Output Verification**
- Check tool definitions to identify required outputs
- Confirm all required outputs are present before publishing
- Use inspect after each processing step to verify inventory



**Validation Patterns**
1. Check that required outputs are explicitly produced by tools (e.g., complete_model from stitch_sheets + calibrate_mosaic)
2. Verify all critical processing steps are included in the workflow
3. Use inspect to confirm inventory contains all required artifacts before submission
4. Ensure assembled_plan is in inventory before final submission
5. Follow tool-specific output requirements: door_positions only comes from resolve_door_positions
