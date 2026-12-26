---
name: dependency-fp01-r14
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Rule**: To deliver *walls_with_openings*, sequentially execute:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve axis crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form a continuous wall network.  
4. **Build wall footprints** (`build_wall_footprints`) from the network.  
5. **Extrude walls** (`extrude_walls`) to create full-height solids.  
6. **Resolve door positions** (`resolve_door_positions`) to locate openings.  
7. **Cut openings** (`cut_openings`) using resolved positions.  
8. **Publish** (`publish`) the final output.  

**Applicability**: Valid when starting stock includes `assembled_plan`, `east_metric`, `source_sheets`, and `west_metric`. Requires no prior wall solids or openings.  

**Observations**:  
- The trajectory confirms this sequence produces `walls_with_openings` with no irreversible failures.  
- Each step’s output is a prerequisite for the next (e.g., `wall_axes` → `split_axes` → `wall_network`).  
- The final `publish` action is accepted, validating the workflow.  

**Unresolved Cases**:  
- **Alternative paths**: Could `build_wall_footprints` be skipped if footprints are inferred from `assembled_plan`? The evidence does not test this.  
- **Tool redundancy**: `stitch_sheets` or `calibrate_mosaic` are unused here; their necessity for other configurations is untested.  

**Caveat**: This sequence works for this instance but does not generalize to all scenarios (e.g., pre-existing wall solids or different fragment calibration methods).
