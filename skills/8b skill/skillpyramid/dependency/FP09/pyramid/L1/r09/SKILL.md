---
name: dependency-fp09-r09
description: |
  Sequential Processing for Complete Model Assembly with Wall Network Reuse
---

### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Room Boundaries First**: `trace_rooms` must precede `build_floor_slabs` and `build_wall_footprints` to establish spatial relationships.  
2. **Floor Slabs and Wall Footprints**: These are foundational steps that must occur before extruding walls or cutting openings.  
3. **Extrusion Before Openings**: `extrude_walls` (producing `wall_solids`) must complete before `cut_openings` to ensure walls exist for openings.  
4. **Publish Final State**: `publish` requires all outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `assembled_plan`, etc.) to be present.  

**Applicability**: Valid for trajectories where starting_stock includes `assembled_plan`, `door_positions`, `split_axes`, `wall_axes`, `wall_network`, `east_metric`, and `west_metric`.  

**Unresolved Cases**:  
- **Alternative Orderings**: Could `build_wall_footprints` precede `trace_rooms`? The evidence does not rule this out, but the observed trajectory prioritizes room boundaries first.  
- **Missing Dependencies**: If `wall_solids` were missing, `cut_openings` would fail, but this case confirms its necessity.  

**Citations**:  
- Trajectory R09 successfully executed the sequence, achieving a `task_success`: `true`.  
- Observations confirm each step’s output was critical for subsequent processing (e.g., `wall_solids` enabled `walls_with_openings`).  

**Note**: This skill is context-specific and does not generalize to all workflows.

## Workflow
1. **Construct Wall Network**: [reuse skill: wall-network-calibration-and-construction | when: `east_metric` and `west_metric` are available | provides: `wall_network`]
2. **Trace Rooms**: Execute `trace_rooms` to identify room boundaries.
3. **Build Floor Slabs**: Use `build_floor_slabs` to create room floor slabs.
4. **Build Wall Footprints**: Generate wall footprints with `build_wall_footprints`.
5. **Extrude Walls**: Run `extrude_walls` to create full-height wall solids.
6. **Cut Openings**: Apply `cut_openings` to schedule door and window openings.
7. **Publish Final State**: Use `publish` to export the completed model.

## Constraints / Guardrails
- Requires calibrated fragments and assembled plan as prerequisites (handled by reused skill)
- Cannot be applied to non-fragmented drawings
- Must precede door resolution and room tracing operations
- Dependent on successful wall network construction from reused skill
