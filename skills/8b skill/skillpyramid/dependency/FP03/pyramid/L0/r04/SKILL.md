---
name: dependency-fp03-r04
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Sequence Requirement for Wall Openings**  
To deliver "walls_with_openings," the trajectory must include **resolve_door_positions** followed by **cut_openings**. The evidence rules out skipping **cut_openings**, as its absence caused publication rejection (trajectory R04, step 6).  

### Observations:  
- **resolve_door_positions** (step 5) produces "door_positions," a prerequisite for **cut_openings**.  
- **cut_openings** (missing in R04) is the sole tool generating "walls_with_openings," the required deliverable.  
- Publishing before **cut_openings** (step 6) failed, confirming that "walls_with_openings" is mandatory.  

### Unresolved Cases:  
- **Alternative Path**: Could "walls_with_openings" be derived indirectly (e.g., via calibrating sheets or stitching)? The tools list no such pathway, so this remains untested.  
- **Dependency Order**: While **split_intersections** and **weld_endpoints** precede **cut_openings** in R04, their necessity for **cut_openings** is not explicitly validated.  

### Applicability:  
This skill applies when the target is "walls_with_openings" and starting_stock includes "door_positions" or its prerequisites. It does not generalize to cases where openings are pre-defined or derived from other tools.  

### Citation:  
Trajectory R04 (FP03) demonstrates that omitting **cut_openings** after **resolve_door_positions** results in publication rejection, confirming the sequence as critical.
