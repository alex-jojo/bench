---
name: multi-select-mr01-r06
description: |
  Skill: Device Enablement for Small In-Person Meetings with Breakout Groups (reuses main-lighting and lectern-amplification-for-training)
---

### Skill: Device Enablement for Small In-Person Meetings with Breakout Groups

**Supported Rules:**  
- [reuse skill: main-lighting | when: meeting setup | provides: foundational lighting]  
- [reuse skill: lectern-amplification-for-training | when: training = true | provides: audio support]  
- **Conditional on breakout_groups:** `f` (Shared whiteboard link) is required when breakout groups are planned (as observed in the trajectory, where `f` was enabled and rewarded).  
- **Conditional on door occupancy:** `b` (Door occupancy sign) is enabled to indicate the room is in use, as it was rewarded in the third step.  
- **Excluded:** `d` (Video conferencing terminal) and `e` (Lectern amplification) are not required when there are no remote attendees or presentations.  

**Unresolved Alternatives:**  
- The trajectory enabled `d` (Video conferencing terminal) despite `remote_attendees` being false. This could suggest an untested possibility that `d` might be required in some edge cases (e.g., if breakout groups use virtual collaboration tools), but the evidence here rules it out for this scenario.  
- The inclusion of `e` (Lectern amplification) without a presentation (`presentation` is false) may indicate a misalignment between the policy and the user's request, but the reward for `e` was 0, implying it is unnecessary here.  

**Applicability:**  
This rule set applies to small in-person meetings without training, presentations, or remote attendees, where breakout groups are planned.  

**Citations:**  
- Trajectory `R06` enabled `f` (rewarded) and `b` (rewarded), while `d` and `e` were not required (reward 0).  
- The final failure suggests the correct on-list should include `a`, `b`, and `f` only.
