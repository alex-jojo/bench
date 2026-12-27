---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



**Critical Workflow Sequence**
1. Start with build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs → publish
2. Always confirm walls_with_openings, door_positions, and floor_slabs in inventory before publishing
3. Follow tool dependency chains: calibrate_mosaic requires stitched sheets, which depend on extrude_walls and stitch_sheets
4. Use inspect after each step to verify available_outputs and remaining resources
5. Validate split_axes, wall_network, and room_boundaries before trace_rooms



**Validation Checks**
- After each processing step, verify available_outputs contains required artifacts
- Confirm floor_slabs and wall_network integration before resolving door positions
- Ensure walls_with_openings is generated before stitching sheets
- Validate calibrate_mosaic requires assembled_plan and metric_mosaic
- Avoid reusing completed processing operations (e.g., already called build_floor_slabs)



**Tool Dependency Rules**
1. Verify tool produces fields to ensure all necessary steps are called
2. Avoid premature publication until all artifacts are confirmed
3. Use inspect to confirm inventory state before any publication attempt
4. Never skip critical tools like cut_openings that generate required outputs
