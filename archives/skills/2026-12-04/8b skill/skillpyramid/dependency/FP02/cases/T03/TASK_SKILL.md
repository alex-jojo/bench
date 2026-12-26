# Floor Slab Construction for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using traced room boundaries and metric mosaic alignment.

## Possible Strategies
1. Trace room boundaries from the wall network
2. Build floor slabs using the traced boundaries
3. Submit the completed floor slabs as deliverable

## Retrieved Lessons
- **Room Boundary Dependency**: `trace_rooms` must precede `build_floor_slabs` (dependency-fp02-r02)
- **Final Step Requirement**: `build_floor_slabs` is a mandatory final step before publication (dependency-fp02-r15)
- **Metric Alignment**: Use `metric_mosaic` as the calibration framework (sequential-floor-plan-assembly)

## Execution Checklist
1. **Confirm Wall Network**: Verify `wall_network` is in inventory (starting_stock includes this)
2. **Trace Rooms**: Execute `trace_rooms` to generate `room_boundaries`
3. **Inspect Boundaries**: Use `inspect` to confirm `room_boundaries` is available
4. **Build Slabs**: Run `build_floor_slabs` with `room_boundaries` as input
5. **Final Inspection**: Check `floor_slabs` is in inventory using `inspect`
6. **Submit Deliverable**: Use `publish` when all required outputs are confirmed

## Cautions
- Do not skip room boundary tracing; it's prerequisite for slab construction
- Ensure metric mosaic alignment is complete before tracing
- Verify all outputs are present before submission to avoid rejection
- Wall network must be fully processed before starting slab construction

Current observations and environment feedback always override this skill.