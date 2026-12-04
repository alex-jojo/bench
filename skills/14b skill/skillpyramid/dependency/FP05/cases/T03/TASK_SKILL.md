# Room Floor Slab Generation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate floor slabs (`floor_slabs`) for enclosed rooms by leveraging a pre-prepared wall network and room boundary tracing.  

## Possible Strategies  
1. Confirm `wall_network` is present in starting_stock (already available).  
2. Use `trace_rooms` to derive `room_boundaries` from the assembled plan.  
3. Execute `build_floor_slabs` using room boundaries as input.  
4. Submit via `publish` only when `floor_slabs` is confirmed in inventory.  

## Retrieved Lessons  
- **wall-network-preparation**: Ensures wall geometry is connected and aligned for accurate room boundary tracing.  
- **dependency-fp05-r02**: Highlights that `trace_rooms` must precede `build_floor_slabs` to ensure room boundaries are available.  
- **dependency-fp05-r12**: Confirms that `trace_rooms` is a prerequisite for generating slabs, even if wall network is preprocessed.  

## Execution Checklist  
1. **Confirm `wall_network` availability**  
   - Verify `wall_network` exists in starting_stock (assembled_plan + calibrated fragments).  

2. **Trace enclosed rooms**  
   - Execute `trace_rooms` to produce `room_boundaries` (required for floor slab generation).  

3. **Build floor slabs**  
   - Use `build_floor_slabs` with `room_boundaries` as input to generate `floor_slabs`.  

4. **Verify deliverable**  
   - Confirm `floor_slabs` is present in available_outputs.  

5. **Submit deliverable**  
   - Use `publish` only when all required outputs (`floor_slabs`) are confirmed.  

## Cautions  
- Ensure `room_boundaries` are generated before executing `build_floor_slabs` (no bypass allowed).  
- Do not rerun `wall-network-preparation` after completion (single-use processing).  
- Verify sufficient work_units remain for `trace_rooms` and `build_floor_slabs` (12 total available).  
- If `room_boundaries` are missing, trace_rooms must be executed explicitly.  

Current observations and environment feedback always override this skill.