# Floor Slab Generation from Assembled Plan  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate floor slabs for enclosed rooms using an assembled plan with pre-defined room boundaries.  

## Possible Strategies  
1. Confirm the assembled_plan is available and contains room boundary data.  
2. If room boundaries are not explicitly defined, generate them via `trace_rooms` using the assembled_plan.  
3. Execute `build_floor_slabs` to produce the required output.  
4. Submit via `publish` once `floor_slabs` is confirmed in inventory.  

## Retrieved Lessons  
- **dependency-fp08-r02**: Assumes `assembled_plan` includes metric calibration and room boundaries; avoids redundant fragment calibration.  
- **dependency-fp08-r12**: Highlights the need for `room_boundaries` before `build_floor_slabs`, even if `assembled_plan` is present.  
- **dependency-fp08-r09**: Confirms `trace_rooms` may be required if room boundaries are not explicitly in starting_stock.  

## Execution Checklist  
1. **Inspect** available_outputs to confirm presence of `room_boundaries`.  
   - If missing, execute `trace_rooms` to derive room boundaries from `assembled_plan`.  
2. **Execute `build_floor_slabs`** to generate floor slabs for enclosed rooms.  
3. **Verify** `floor_slabs` is in confirmed inventory.  
4. **Publish** the deliverable using the `publish` tool.  

## Cautions  
- Assumes `assembled_plan` contains sufficient room boundary data; if not, `trace_rooms` may be required first.  
- Avoid redundant operations if room boundaries are already defined in starting_stock.  
- Ensure `floor_slabs` is the only output in inventory before submission to prevent voiding the order.  

Current observations and environment feedback always override this skill.