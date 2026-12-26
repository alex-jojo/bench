# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for all enclosed rooms using traced room boundaries and an existing wall network.

## Possible Strategies
1. Trace room boundaries from the assembled plan
2. Build floor slabs using room boundaries and wall network data
3. Validate completion through inventory inspection

## Retrieved Lessons
- **dependency-fp01-r12**: Requires traced room boundaries (`room_boundaries`) and valid wall network (`wall_network`)
- **dependency-fp01-r02**: Sequential wall analysis and room tracing are prerequisites
- **modularized-floor-plan-assembly-schema**: Wall network creation and room tracing must precede floor slab construction

## Execution Checklist
1. **Confirm room boundaries**:  
   - Use `inspect` to verify `room_boundaries` exists in available_outputs  
   - If missing, execute `trace_rooms` with `assembled_plan` as input

2. **Build floor slabs**:  
   - Execute `build_floor_slabs` with `room_boundaries` and `wall_network` as inputs  
   - Confirm output `floor_slabs` appears in available_outputs

3. **Final validation**:  
   - Use `inspect` to ensure `floor_slabs` is present and all required outputs are complete  
   - Execute `publish` to submit the deliverable

## Cautions
- **Missing room boundaries**: Tracing rooms is critical - omitting this step will invalidate the workflow  
- **Wall network dependency**: Requires pre-existing `wall_network` from starting stock  
- **Work unit constraints**: Consumes 2 work units (1 for `trace_rooms`/`build_floor_slabs`, 0 for `publish`)  
- **Order sensitivity**: Must follow `trace_rooms` → `build_floor_slabs` sequence  

Current observations and environment feedback always override this skill.