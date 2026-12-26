---
name: dependency-fp06-r12
description: |
  Provisional Skill: Sequential Wall and Room Preparation for Floor Slabs with Reused Wall Workflow
---

### Provisional Skill: Sequential Wall and Room Preparation for Floor Slabs with Reused Wall Workflow  
**Purpose**  
Generate floor slabs by reusing a standardized wall preparation sequence and adding room boundary tracing.  

**When to Use**  
When the target requires floor slabs and the inventory includes `assembled_plan`, `metric_mosaic`, and `wall_axes`.  

**Inputs / Expected Context**  
- `assembled_plan`  
- `metric_mosaic`  
- `wall_axes` (from `extract_wall_axes`)  
- `split_axes` (from `split_intersections`)  

**Workflow**  
1. **Reuse Wall Preparation**:  
   [reuse skill: wall-preparation-sequence | when: `assembled_plan` and `metric_mosaic` are available | provides: `wall_network`, `wall_footprints`, `wall_solids`, `door_positions`]  
2. **Trace Rooms**: Use `trace_rooms` to generate `room_boundaries` from wall footprints.  
3. **Build Floor Slabs**: Execute `build_floor_slabs` using `room_boundaries` and prior wall operations.  

**Verification**  
Confirm the presence of `room_boundaries`, `build_floor_slabs`, and the outputs from `wall-preparation-sequence` in the inventory after execution.  

**Constraints / Guardrails**  
- Must execute `wall-preparation-sequence` before `trace_rooms`.  
- Requires `assembled_plan` and `metric_mosaic` as prerequisites.  
- Cannot repeat wall preparation steps after the sequence is completed.  

**Output**  
- `room_boundaries`  
- `floor_slabs`  
- `wall_network`  
- `wall_footprints`  
- `wall_solids`  
- `door_positions`
