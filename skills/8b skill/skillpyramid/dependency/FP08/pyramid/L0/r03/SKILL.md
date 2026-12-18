---
name: dependency-fp08-r03
description: |
  Skill: **Floor Slabs Construction as a Required Precondition for Publication**
---

### Skill: **Floor Slabs Construction as a Required Precondition for Publication**

**Supported Rules:**  
1. **Floor Slabs Must Be Built Before Publication**: The trajectory's failed publication (step 6) indicates that the `complete_model` deliverable requires the `floor_slabs` output, which was never generated. The `build_floor_slabs` tool is explicitly needed to produce this artifact, as it is a prerequisite for the final deliverable.  
   - *Applicability*: This rule applies when the target deliverable includes "room floors" (as stated in the work order).  
   - *Observation*: The trajectory's `available_outputs` after step 5 lack `floor_slabs`, and publication was rejected, confirming its absence invalidates the candidate.  

2. **Order of Operations**: The `build_floor_slabs` tool should be executed **after** `extrude_walls` (to ensure wall solids exist) but **before** `cut_openings` or `resolve_door_positions` (to align floor slabs with wall openings).  
   - *Applicability*: This sequence ensures structural coherence between floors and walls.  
   - *Observation*: The trajectory omitted `build_floor_slabs`, leading to incomplete artifacts.  

**Untested Possibility**:  
- Could `floor_slabs` be optional in some configurations?  
  - *Evidence Rules It Out*: The work order explicitly requires "room floors" in the target, and the rejection of publication confirms `floor_slabs` is mandatory.  

**Alternative Explanations**:  
- Missing tools (e.g., `build_floor_slabs`) are the only unresolved case. Other steps (e.g., `trace_rooms`, `cut_openings`) were completed, so their absence is not the root cause.  

**Trajectory ID Reference**:  
- **R03** (FP08): The failed publication in step 6 directly links to the absence of `floor_slabs` in `available_outputs`.  

**Conclusion**:  
This skill emphasizes that `floor_slabs` are critical for the `complete_model` deliverable. Future tasks must include `build_floor_slabs` after `extrude_walls` but before final steps.
