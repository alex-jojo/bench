

Check required_output in available_outputs. If missing, perform necessary processing steps to generate it.

If required_output depends on multiple steps, ensure all predecessor operations (e.g., cut_openings before publish) are completed.

## Sequence: Extract wall axes → split intersections → weld endpoints → resolve door positions → publish
Use this order to prepare spatial data before finalizing door positions and submitting the work order.

Before publishing, verify that all required outputs (e.g., walls_with_openings, floor_slabs) are present in available_outputs.
