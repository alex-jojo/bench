---
name: dependency-fp10-r10
description: |
  Provisional Skill: Floor-Plan Completion Sequence
---

### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Door Position Resolution → Room Tracing → Floor Slabs → Wall Footprints → Wall Extrusion → Openings Cut → Publication**  
   - Resolving door positions (`resolve_door_positions`) and tracing rooms (`trace_rooms`) must precede building floor slabs (`build_floor_slabs`) and wall footprints (`build_wall_footprints`).  
   - Extruding walls (`extrude_walls`) requires wall footprints and room boundaries.  
   - Cutting openings (`cut_openings`) depends on wall solids and door positions.  
   - Publication (`publish`) requires all prior steps to complete the `complete_model`.  

**Applicability:**  
Valid for trajectories where starting_stock includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`.  

**Unresolved Cases:**  
- Alternative sequences (e.g., extruding walls before resolving door positions) may exist but are not tested here.  
- The dependency between `stitch_sheets`/`calibrate_east_west` and other steps is unexplored in this instance.  

**Observations:**  
- Trajectory R10 confirms this sequence works for the target deliverable.  
- No irreversible failures occurred, and publication was accepted.  

**Caveats:**  
- This rule is provisional; other workflows might succeed under different conditions.  
- Missing inputs (e.g., `source_sheets`) do not invalidate the sequence but may affect broader tasks.  

**Cited Evidence:**  
- Trajectory R10 (steps 1–7) demonstrates the sequence’s validity.  
- All outputs are available for publication, aligning with the required `complete_model`.
