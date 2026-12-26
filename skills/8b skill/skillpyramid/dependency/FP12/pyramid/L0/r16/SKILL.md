---
name: dependency-fp12-r16
description: |
  Provisional Skill: **Floor Slabs Construction as a Mandatory Precondition for Publication**
---

### Provisional Skill: **Floor Slabs Construction as a Mandatory Precondition for Publication**

#### **Supported Rule**  
The deliverable **"floor_slabs"** must be generated before invoking the **publish** tool. Its absence directly causes publication rejection, as evidenced by trajectory **R16** (FP12 instance).  

#### **Observations**  
- **Trajectory R16** failed to include the **build_floor_slabs** operation, leaving **floor_slabs** absent from the inventory.  
- The **publish** step was rejected despite completing other steps (e.g., `extrude_walls`, `cut_openings`), confirming that **floor_slabs** is a required output for acceptance.  
- The **starting_stock** did not include **floor_slabs**, and no subsequent tool in the trajectory produced it.  

#### **Ruled-Out Possibility**  
- **floor_slabs** cannot be derived from other outputs (e.g., `wall_solids`, `walls_with_openings`, or `room_boundaries`). The only tool producing it is **build_floor_slabs**, which was omitted.  

#### **Untested Possibility**  
- Alternative workflows might prioritize **build_floor_slabs** earlier or integrate it with other steps (e.g., after `trace_rooms`). However, this trajectory does not test such dependencies.  

#### **Applicability**  
This rule applies to work orders requiring **floor_slabs** as a deliverable. It does not generalize to cases where **floor_slabs** might be implicitly generated via unobserved tools or workflows.  

#### **Caveat**  
A single failure (R16) does not prove **floor_slabs** is always required, but it establishes that its absence **rules out** successful publication in this context.
