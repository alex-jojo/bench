---
name: dependency-fp07-r01
description: |
  Provisional Skill: Floor Slab Construction Dependency Chain
---

### Provisional Skill: Floor Slab Construction Dependency Chain

**Supported Rule**:  
To produce `floor_slabs`, the following steps must be executed in sequence:  
1. **Stitch sheets** (`stitch_sheets`) to create `assembled_plan`.  
2. **Extract wall axes** (`extract_wall_axes`) from the plan.  
3. **Split intersections** (`split_intersections`) to refine axes.  
4. **Weld endpoints** (`weld_endpoints`) to form a wall network.  
5. **Build wall footprints** (`build_wall_footprints`) based on the network.  
6. **Trace rooms** (`trace_rooms`) to identify room boundaries.  
7. **Build floor slabs** (`build_floor_slabs`) using the room boundaries.  

**Applicability**:  
This chain is required when starting stock lacks `wall_footprints`, `room_boundaries`, or `floor_slabs`. The sequence ensures dependencies are met for room boundary detection and slab generation.  

**Unresolved Cases**:  
- If `wall_footprints` or `room_boundaries` are already present, steps 5–6 may be skipped.  
- Alternative workflows might bypass `stitch_sheets` if the `assembled_plan` is pre-existing.  

**Evidence**:  
Trajectory R01 confirms this chain was successful. Missing any step (e.g., omitting `trace_rooms`) would void the `floor_slabs` output, as observed in the `candidate_voided` status of failed attempts.  

**Caveat**:  
This sequence is context-specific to the starting stock (`east_metric`, `west_metric`, `source_sheets`). Other instances with different initial artifacts may require adjustments.
