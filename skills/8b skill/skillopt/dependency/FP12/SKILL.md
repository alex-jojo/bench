

## Required Output Dependency
When the target specifies a required_output, verify that the tool producing this output is executed and the output appears in available_outputs before using the submission tool.

## Wall Preparation Sequence
Execute wall operations in this order: extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → extrude_walls. This creates a coherent wall network for accurate door placement and structural integrity.

## Final Publication Check
Only use the publish tool when walls_with_openings is confirmed in the inventory. This guarantees all required artifacts are available for acceptance.

## Workflow Finality
Publish final deliverable using the publish tool as the last step after all required processing. This ensures proper completion protocol.
