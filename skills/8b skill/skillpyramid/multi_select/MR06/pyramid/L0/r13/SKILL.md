---
name: multi-select-mr06-r13
description: |
  Skill: Device Configuration for In-Person Training with Presentation
---

### Skill: Device Configuration for In-Person Training with Presentation  
**Supported Rules:**  
- **Always Required:** Main lighting (`a`) and door occupancy sign (`b`) are always enabled for in-person attendance.  
- **Attribute-Driven:**  
  - **Training (`training = true`)** requires lectern amplification (`e`).  
  - **Presentation (`presentation = true`)** necessitates projector (`c`).  
- **Excluded Devices:** Video conferencing terminal (`d`) and shared whiteboard link (`f`) are omitted due to `remote_attendees = false` and `breakout_groups = false`.  

**Evidence:**  
- Trajectory **R13** enabled `a`, `b`, `c`, and `e` successfully, aligning with the attributes.  
- The final `ready()` call confirmed the correct setup, rewarding 4/4 points.  

**Unresolved Alternatives:**  
- Could `f` (whiteboard) be required in edge cases with unmentioned collaborative tools?  
- Might `x` (music) be needed for ambiance, though not indicated in the request.  

**Applicability:**  
Valid for small in-person training sessions with presentations, no remote attendees, and no breakout groups. Does not apply to large meetings or hybrid events.
