# Floor-Plan Floor Slab Generation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate `floor_slabs` for enclosed rooms using an assembled plan and room boundary tracing.  

## Possible Strategies  
1. Confirm room boundaries via `trace_rooms` if not already present in inventory.  
2. Use `build_floor_slabs` to construct slabs based on identified room boundaries.  
3. Verify output completeness by ensuring `floor_slabs` is in the confirmed inventory.  

## Retrieved Lessons  
- **floor-plan-model-assembly-composition**: Sequential execution pattern for room-based output generation.  
- **dependency-fp06-r07**: Ensure wall network and footprints are available before slab construction.  
- **dependency-fp06-r14**: Shared wall network dependencies in plan assembly.  

## Execution Checklist  
1. **Inspect** to verify if `room_boundaries` are already in the inventory.  
   - If missing, execute `trace_rooms` using `assembled_plan` to generate room boundaries.  
2. **Execute `build_floor_slabs`** using confirmed `room_boundaries` as input.  
   - Ensure `work_units` ≥ 1 (1 unit consumed by this operation).  
3. **Verify** `floor_slabs` is present in the confirmed inventory.  
4. **Publish** if required by the task (though not strictly necessary for this deliverable, it ends the work order).  

## Cautions  
- Avoid redundant `trace_rooms` execution if `assembled_plan` already contains implicit room boundary data.  
- Verify no prior `floor_slabs` construction attempts have been made (single-use processing rule).  
- Ensure sufficient `work_units` remain (1 unit required for `build_floor_slabs`).  
- If `room_boundaries` depend on wall network data, ensure `wall_network` is present (via `wall-axis-network-construction` if needed).  

Current observations and environment feedback always override this skill.