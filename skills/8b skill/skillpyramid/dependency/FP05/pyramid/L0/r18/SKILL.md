---
name: dependency-fp05-r18
description: |
  Provisional Skill: Floor Slab Construction Sequence
---

### Provisional Skill: Floor Slab Construction Sequence

**Supported Rule**:  
To deliver floor slabs for all enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **Weld endpoints** to form a wall network (`wall_network`).  
2. **Build wall footprints** (`wall_footprints`).  
3. **Trace rooms** to identify room boundaries (`room_boundaries`).  
4. **Build floor slabs** directly from the traced room boundaries.  

**Applicability**:  
This sequence is valid when the starting inventory includes `assembled_plan`, `split_axes`, `wall_axes`, and metric calibrations (`east_metric`, `west_metric`). It assumes wall footprints and room boundaries are derived from the plan and axes, bypassing steps like `extrude_walls` or `cut_openings`.  

**Unresolved Cases**:  
- **Alternative Path**: Could `wall_solids` (from `extrude_walls`) replace `wall_footprints`? The evidence does not test this, as the trajectory skips extrusion.  
- **Dependency on Metrics**: The use of `east_metric` and `west_metric` suggests calibration is required for alignment, but their exact role in floor slab construction remains untested.  

**Cited Evidence**:  
Trajectory `R18` (FP05) successfully executed this sequence, producing `floor_slabs` without failure. The inventory at step 4 included all intermediate outputs, confirming the workflow’s validity under these conditions.  

**Note**: This rule applies to the recorded instance but cannot be generalized as an "always" rule. Other workflows may vary based on starting stock or tool availability.
