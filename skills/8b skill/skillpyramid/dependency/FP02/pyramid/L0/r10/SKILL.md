---
name: dependency-fp02-r10
description: |
  Provisional Skill: **\"walls_with_openings\" requires resolving door positions and cutting openings after axis splitting**
---

### Provisional Skill: **"walls_with_openings" requires resolving door positions and cutting openings after axis splitting**

#### **Supported Rules**  
1. **Axis Splitting Precedes Openings**: Splitting wall axes (`split_intersections`) is a prerequisite for locating openings. The trajectory confirms that `split_axes` is generated, but the subsequent step to resolve door positions (`resolve_door_positions`) is missing.  
2. **Door Position Resolution**: The `resolve_door_positions` tool is necessary to determine opening coordinates, which is a prerequisite for `cut_openings`.  
3. **Missing Critical Steps**: The trajectory fails to produce `walls_with_openings` because it skips `resolve_door_positions` and `cut_openings`, which are required to cut openings into wall solids.  

#### **Observations**  
- **Trajectory R10** (ID: FP02) completes steps up to `split_intersections` but does not execute `resolve_door_positions` or `cut_openings`.  
- **Publication Rejection**: The final `publish` step fails because `walls_with_openings` is absent from the inventory, confirming the necessity of the missing steps.  

#### **Unresolved Cases**  
- **Alternative Path**: Could `cut_openings` be applied directly to unsplit axes (e.g., `wall_axes`)? The trajectory does not test this, so it remains unverified.  
- **Tool Dependencies**: The order of `resolve_door_positions` relative to `split_intersections` is untested; the current workflow assumes splitting must precede door resolution.  

#### **Applicability**  
This skill applies to workflows requiring `walls_with_openings` as a deliverable. It is invalid if the target is to produce `assembled_plan` or `metric_mosaic` alone.  

#### **Citation**  
- **Trajectory R10** (FP02) demonstrates that omitting `resolve_door_positions` and `cut_openings` leads to publication rejection.  
- **Tool Dependencies**: `cut_openings` depends on `door_positions`, which depends on `split_axes`.
