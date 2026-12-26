---
name: dependency-fp10-r10
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the complete floor-plan model is achieved by sequentially resolving door positions, tracing rooms, building floor slabs and wall footprints, extruding walls, cutting openings, and publishing. The required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, etc.) are generated through this ordered sequence, confirming that all artifacts are present for submission.  

**Supported Rules:**  
- **Order of Processing:** Door positions must be resolved before tracing rooms and building walls, as `door_positions` is a prerequisite for `cut_openings`.  
- **Dependency on Starting Stock:** `split_axes` and `wall_axes` from the starting stock enable wall network and axis processing without requiring additional steps.  
- **Final Submission:** Publishing is valid only when all required outputs (`complete_model`) are confirmed in the inventory.  

**Untested Possibility:**  
The use of `split_intersections` (to split axes at junctions) is not required here, as `split_axes` from the starting stock already provides the necessary split axes. This suggests that axis splitting may be optional depending on the input state, though the trajectory did not test this alternative.  

**Alternative Explanation:**  
The absence of `split_intersections` in the trajectory could be due to the availability of pre-splitted axes (`split_axes`) from the starting stock, rather than a failure to split axes. This preserves the possibility that axis splitting is context-dependent.
