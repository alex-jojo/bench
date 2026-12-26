---
name: dependency-fp02-r11
description: |
  Provisional Skill: Building Floor Slabs Requires Sequential Wall and Room Preparation
---

### Provisional Skill: Building Floor Slabs Requires Sequential Wall and Room Preparation  

**Supported Rules**:  
1. **Dependency Chain**: To produce `floor_slabs`, the following steps must be completed in sequence:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.  
   - This chain ensures wall structures are defined, intersections resolved, endpoints joined, rooms identified, and finally floor slabs generated.  

2. **Inventory Requirements**: The starting stock (`assembled_plan`, `metric_mosaic`, `source_sheets`) must be present to initiate the workflow.  

**Applicability**:  
- Valid for tasks requiring `floor_slabs` as the deliverable, provided the initial inventory includes `assembled_plan` and `metric_mosaic`.  

**Unresolved Cases**:  
- **Alternative Order**: Could `trace_rooms` be performed before `split_intersections`? The trajectory rules this out, as `split_intersections` (step 2) depends on `wall_axes` (step 1), and `trace_rooms` (step 4) requires `wall_network` (step 3).  
- **Missing Inputs**: If `assembled_plan` or `metric_mosaic` is absent, `build_floor_slabs` cannot proceed, but this is not tested in the provided trajectory.  

**Cited Evidence**:  
- Trajectory R11 (instance FP02) demonstrates the sequence and confirms success via `process_score` reaching 1.0.  
- Observations show each step’s output is critical for the next (e.g., `split_axes` → `wall_network`, `room_boundaries` → `floor_slabs`).  

**Note**: This skill applies to the specific instance and conditions described. Generalization requires further validation.
