---
name: dependency-fp11-r19
description: |
  Skill: **Mandatory Wall and Floor Construction Before Publication**
---

### Skill: **Mandatory Wall and Floor Construction Before Publication**

**Supported Rules:**  
1. **Floor and Wall Solids are prerequisites for complete_model:**  
   - The `build_floor_slabs` and `extrude_walls` tools must be used to generate `floor_slabs` and `wall_solids` before any openings or final assembly.  
   - The trajectory (R19) failed to include these steps, leaving critical components missing when `publish` was called.  

2. **Door Openings Require Explicit Processing:**  
   - `cut_openings` and `resolve_door_positions` must be executed to create `walls_with_openings` and `door_positions`.  
   - The absence of these outputs in the final inventory (`available_outputs`) directly caused the publication rejection.  

**Applicability:**  
This rule applies to all instances where the target deliverable includes "room floors and walls with scheduled door openings." It ensures that structural elements (floors, walls) and their modifications (openings) are explicitly constructed.  

**Unresolved Cases:**  
- **Alternative Path:** Could `wall_network` or `room_boundaries` implicitly represent sufficient wall/floor data?  
  - **Evidence Rules Out:** The publication rejection (step 7) confirms missing `walls_with_openings` and `floor_slabs`, which are explicitly required by the work order.  
- **Untested Possibility:** Could `stitch_sheets` or `calibrate_mosaic` substitute for wall/floor construction?  
  - **Evidence Rules Out:** These tools handle plan registration and calibration, not structural element creation.  

**Citation:**  
Trajectory R19’s failure (step 7) validates that omitting `build_floor_slabs`, `extrude_walls`, and `cut_openings` results in an incomplete model.
