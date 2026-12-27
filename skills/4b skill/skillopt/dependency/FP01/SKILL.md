

### Rule: Required Output Availability
If the submission tool is called and the required_output is not in available_outputs, then publication is rejected. This applies to all tasks where required_output is not produced by any executed tool.

### Rule: Tool-Output Mapping
The required_output must be produced by the corresponding tool. For example:
- 'walls_with_openings' requires 'cut_openings'
- 'door_positions' requires 'resolve_door_positions'
- 'complete_model' requires no specific tool (but must be implied by all required outputs)

### Rule: Submission Condition
Publication is only allowed when all required outputs are present in available_outputs, as confirmed by the last receipt.

If required_output == 'walls_with_openings' and available_outputs does not contain 'assembled_plan', then perform: split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish.

If required_output == 'floor_slabs' and available_outputs does not contain 'east_metric', then perform: calibrate_east_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs → publish.

weld_endpoints -> trace_rooms -> build_floor_slabs -> publish
