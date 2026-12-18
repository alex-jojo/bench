---
name: dependency-fp12-r12
description: |
  Assembles a complete model by sequentially executing core construction operations with resolved door positions.
---

### Provisional Skill:  
**Sequence of Processing Steps for Complete Model Assembly**  
In the trajectory R12, the successful completion of the work order required the following ordered processing steps:  
1. **Trace rooms** to establish `room_boundaries`.  
2. **Build floor slabs** using `floor_slabs`.  
3. **Construct wall footprints** to generate `wall_footprints`.  
4. **Extrude walls** into full-height solids (`wall_solids`).  
5. [reuse skill: resolve-door-positions | when: wall network is complete | provides: door_positions]  
6. **Cut openings** in walls to produce `walls_with_openings`.  
7. **Publish** the final deliverable `complete_model` once all prerequisites are met.  

**Observations Establish:**  
- The sequence ensures all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, etc.) are generated and available for the final publication.  
- The starting_stock included `assembled_plan` and `metric_mosaic`, which were not modified, indicating they are prerequisites or intermediate artifacts.  
- The order of operations (e.g., extruding walls before cutting openings) aligns with logical dependencies (walls must exist before openings are cut).  

**Untested Possibilities:**  
- Alternative sequences (e.g., resolving door positions before extruding walls) might still work in other cases, but this trajectory does not validate or invalidate them.  
- The role of `split_axes` or `wall_network` in this instance is untested; their absence from the final deliverable suggests they are intermediate steps not required for publication.  

**Ruled Out in This Case:**  
- Repeating completed steps (e.g., recalibrating sheets) would void the candidate, as confirmed by the irreversible failure mechanism.  
- Missing inputs (e.g., lacking `door_positions` before `cut_openings`) would prevent the workflow from proceeding, but this trajectory avoided such errors.  

**Unresolved Cases:**  
- The necessity of `metric_mosaic` and `assembled_plan` for the final deliverable remains untested; their inclusion in starting_stock may be coincidental or required for alignment.  
- The exact criteria for "complete_model" acceptance (e.g., whether all outputs must be present) are not explicitly defined in the trajectory.  

This skill applies specifically to the instance R12 and cannot be generalized as an absolute rule. Alternative workflows may exist, but this trajectory demonstrates a valid path.
