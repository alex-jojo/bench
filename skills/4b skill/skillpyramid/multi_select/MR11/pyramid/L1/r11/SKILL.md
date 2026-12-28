---
name: multi-select-mr11-r11
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**  
- [reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]

**Evidence for Inclusion:**  
- Main lighting (a) is enabled in the trajectory and remains on in the final on-list, consistent with always being required.  
- Door occupancy sign (b), projector (c), and lectern amplification (e) are enabled in the trajectory and remain on, aligning with the need for training with large meetings and no breakout groups.  

**Evidence for Exclusion:**  
- Shared whiteboard link (f) is not required based on the attributes:  
  - Breakout groups are false, so no need for shared whiteboard link.  
  - Large meeting is true but does not necessitate f per policy.  

**Unresolved Alternatives:**  
- Projector (c) could be required if breakout groups need individual displays, but the evidence does not confirm this.  
- Background music (x) might be optional for ambiance, but the policy does not explicitly link it to the attributes.  

**Final Decision:**  
The correct devices are **a**, **b**, **c**, and **e**. The trajectory’s inclusion of **f** caused the task to fail, as these are not required by the attributes.
