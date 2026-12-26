---
name: dependency-fp05-r01
description: |
  Door Position Calibration Workflow with Reused Wall Network Construction
---

### Door Position Calibration Workflow

**Established Rules**  
1. **Calibration Prerequisite**: If `east_metric` is not in starting_stock, calibrate the east sheet (`calibrate_east_sheet`) before stitching. This trajectory confirmed `west_metric` was needed but `east_metric` was already present.  
2. **Sheet Assembly**: Stitch fragments (`stitch_sheets`) to produce `assembled_plan` as a prerequisite for wall-axis extraction.  
3. **Wall Network Construction**:  
   - [reuse skill: wall-network-construction | when: preparing wall geometry | provides: connected wall network]  
   - This sequence is required to resolve door positions in model coordinates.  
4. **Door Position Resolution**: Use `resolve_door_positions` on the completed `wall_network` to generate `door_positions`, the target output.  

**Observations from Trajectory R01**  
- `east_metric` was available in starting_stock, so `calibrate_east_sheet` was unneeded here.  
- The sequence `stitch_sheets → extract_wall_axes → [reuse wall-network-construction] → resolve_door_positions` was valid and sufficient for publication.  

**Untested Possibilities**  
- Could `split_intersections` and `weld_endpoints` be reordered? (Not ruled out; dependency order is inferred but not strictly enforced by the system.)  
- Could `resolve_door_positions` bypass wall-network steps if door data is directly derivable from `assembled_plan`? (Ruled out by this trajectory’s success; wall-network steps were required.)  

**Submission Requirement**  
Publish only when `door_positions` is confirmed in available_outputs, as it was in step 7 of R01.  

**Alternative Explanations**  
- If `east_metric` were missing, calibration would be mandatory.  
- Other paths (e.g., skipping `split_intersections`) might fail silently unless tested.
