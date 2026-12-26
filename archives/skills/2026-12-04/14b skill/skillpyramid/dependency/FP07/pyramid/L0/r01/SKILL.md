---
name: dependency-fp07-r01
description: |
  Provisional Skill: Floor Slab Fabrication Workflow
---

### Provisional Skill: Floor Slab Fabrication Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, the following sequence is required:  
1. **Stitch fragments** (`stitch_sheets`) to assemble the plan.  
2. **Extract and split wall axes** (`extract_wall_axes` → `split_intersections`).  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network.  
4. **Trace room boundaries** (`trace_rooms`) using the network.  
5. **Build floor slabs** (`build_floor_slabs`) from the room boundaries.  

**Applicability:**  
This workflow applies when starting with calibrated fragments (`east_metric`, `west_metric`) and source sheets, as in trajectory **R01**. The required output `floor_slabs` depends on `room_boundaries`, which in turn requires a complete wall network derived from processed axes.

**Unresolved Cases:**  
- **Untested possibility:** Could `stitch_sheets` be skipped if `assembled_plan` is already present in `starting_stock`?  
- **Evidence rules out:** Building `floor_slabs` without first tracing rooms (`trace_rooms`) or welding wall endpoints (`weld_endpoints`).  

**Cited Trajectory:**  
- **R01** confirms the necessity of processing axes, welding, and room tracing before slab generation.  

**Alternative Explanations:**  
- If `assembled_plan` were pre-supplied, `stitch_sheets` might be redundant.  
- Other deliverables (e.g., `metric_mosaic`) may require calibration steps not tested here.
