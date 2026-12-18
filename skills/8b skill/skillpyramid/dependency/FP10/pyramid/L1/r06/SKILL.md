---
name: dependency-fp10-r06
description: |
  Skill: **Build Floor Slabs After Wall Network Completion with Wall Extrusion**
---

### Skill: **Build Floor Slabs After Wall Network Completion with Wall Extrusion**

#### **Supported Rules**
1. **Mandatory Step**: To fulfill the target of delivering floor slabs for every enclosed room, the `build_floor_slabs` tool must be executed **after** the wall network is completed. This is inferred from the trajectory's failure to produce `floor_slabs` despite completing wall-related operations (`wall_network`).  
   - **Applicability**: Valid only when `wall_network` is present in the inventory and `floor_slabs` is required as the deliverable.  
   - **Evidence**: The trajectory (R06) completed `weld_endpoints` but skipped `build_floor_slabs`, leading to a publication rejection. This rules out the possibility of deriving `floor_slabs` from earlier outputs like `assembled_plan` or `metric_mosaic`.  

2. **Single-Use Constraint**: Repeating `build_floor_slabs` or using it with missing inputs (e.g., no `wall_network`) would void the candidate, as per the public instructions.  

#### **Unresolved Cases**
- **Alternative Path**: Could `floor_slabs` be generated indirectly via `calibrate_mosaic` or `stitch_sheets`? The evidence does not support this, as these tools produce calibration outputs, not structural elements.  
- **Tool Dependency**: The trajectory’s failure does not confirm whether `build_floor_slabs` requires additional inputs (e.g., room boundaries or door positions).  

#### **Citations**
- **Trajectory R06**: Steps 1–3 completed wall network operations but omitted `build_floor_slabs`, resulting in a rejected publication.  
- **Tool Constraints**: The `build_floor_slabs` tool is explicitly listed as producing `floor_slabs`, which is the required output for the work order.  

This skill is provisional and applies only to instances where the workflow includes wall network creation but lacks explicit floor slab generation.

### **Rewritten Workflow**
[reuse skill: extrude_and_cut | when: wall_network is present | provides: walls_with_openings]

1. **Verify Wall Network**: Confirm `wall_network` exists in inventory.  
2. **Extrude and Cut Walls**: Trigger `extrude_and_cut` to generate `walls_with_openings` via `extrude_walls` and `cut_openings`.  
3. **Build Floor Slabs**: Execute `build_floor_slabs` only after `walls_with_openings` is confirmed in `available_outputs`.  

### **Constraints / Guardrails**
- **Mandatory Order**: `extrude_and_cut` must precede `build_floor_slabs`.  
- **Dependency Chain**: `extrude_and_cut` requires `wall_footprints` and `door_positions` as inputs.  
- **No Redundancy**: Does not include unnecessary steps like `split_intersections` or `weld_endpoints`.  
- **Single-Use Enforcement**: Repeating `build_floor_slabs` or using it with missing inputs voids the candidate.
