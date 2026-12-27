# Build Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs for every enclosed room by executing the build_floor_slabs tool when source sheets are available in the starting stock.

## Possible Strategies
1. Confirm the presence of source sheets in the starting stock.  
2. Execute the `build_floor_slabs` tool to generate the required output.  
3. Verify that `floor_slabs` is confirmed in the inventory before publication.  

## Retrieved Lessons
- **dependency-fp10-r03**: The sequence `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` is validated for floor slab generation. However, this skill bypasses prior steps when source sheets are directly available.  
- **floor-plan-model-construction**: Calibration and axis extraction are not required here, as the task focuses on direct slab generation from source sheets.  

## Execution Checklist
1. **Inspect** the current inventory to confirm `source_sheets` are present (required input for `build_floor_slabs`).  
2. **Call `build_floor_slabs`** to produce `floor_slabs` (direct output of the tool).  
3. **Inspect** again to verify `floor_slabs` is in `available_outputs`.  
4. **Publish** the deliverable only after confirming `floor_slabs` is confirmed in the inventory.  

## Cautions
- Ensure no prior processing of `build_floor_slabs` has occurred (single-use tool).  
- Verify `source_sheets` are in the starting stock before executing the tool.  
- If `floor_slabs` is already in the inventory, avoid redundant processing to prevent voiding the candidate.  

Current observations and environment feedback always override this skill.