

## Required Processing Sequence
Always execute: calibrate_sheets → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs → resolve_door_positions → cut_openings before submission

## Pre-Submission Validation
Before using publish, confirm all required outputs specified in the task are in available_outputs. If missing, execute the necessary processing steps to generate them using the tool associated with that output.

## Dependency Check
Only execute a tool if all its input requirements are present in available_outputs. If missing, prioritize generating the missing prerequisite first.

Process walls by first building footprints, then extruding, resolving door positions, and cutting openings before publishing
