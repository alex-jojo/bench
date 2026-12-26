# Room Floor Slab Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural floor plan processing to deliver room-specific floor slabs from a calibrated plan

## Possible Strategies
1. Trace enclosed rooms from the assembled plan to define boundaries
2. Generate floor slabs using room-specific parameters
3. Confirm output completeness before final publication

## Retrieved Lessons
- From *floor-plan-assembly-publication-workflow*: Room boundary tracing must precede floor slab generation
- From *dependency-fp01-r10*: Resource constraints require minimal processing sequence
- From *dependency-fp01-r12*: Sequential processing ensures spatial coherence between plan data and output

## Execution Checklist
1. **Confirm assembled_plan integrity** through inspection if needed
2. **Trace enclosed rooms** using `trace_rooms` to produce `room_boundaries`
3. **Build floor slabs** with `build_floor_slabs` using room boundaries
4. **Verify inventory** contains `floor_slabs` before submission
5. **Publish deliverable** only when all required outputs are confirmed

## Cautions
- Never skip `trace_rooms` - room boundaries are prerequisite for slab generation
- Ensure work_units availability before executing processing steps
- Avoid redundant processing of already completed operations
- Publication requires explicit confirmation of `floor_slabs` in inventory
- Do not assume `room_boundaries` are present in starting_stock

Current observations and environment feedback always override this skill.