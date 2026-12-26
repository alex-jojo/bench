---
name: multi-select-mr08-r13
description: |
  Skill: Device Configuration for Training with Breakout Groups
---

### Skill: Device Configuration for Training with Breakout Groups  
**Rules:**  
- **If** `training` is true **and** `breakout_groups` is true:  
  - **Require** devices `b`, `c`, `e`, `f` to be **on**.  
  - **Turn off** device `y` if it was initially on.  
  - **Keep** devices `a` and `d` in their initial state (on).  
- **If** `training` is true **but** `breakout_groups` is false:  
  - **Unresolved**: Evidence does not specify device states for this case.  
- **If** `breakout_groups` is true **but** `training` is false:  
  - **Unresolved**: Evidence does not specify device states for this case.  

**Evidence:**  
- In **R13**, `training` and `breakout_groups` were both true. The trajectory shows devices `b`, `c`, `e`, `f` were turned on (rewarded), while `y` was turned off (rewarded). Devices `a` and `d` remained on.  
- **Excluded**: `presentation` (true) and `remote_attendees` (false) did not influence device states in this case.  
- **Unresolved**: No historical episodes match `training` true and `breakout_groups` false or vice versa, so alternative rules cannot be validated.  

**Caveats:**  
- This skill applies only to the specific combination of `training` and `breakout_groups` being true.  
- Device `y`’s state depends on initial conditions; turning it off may be required in this scenario but not universally.  
- Other attribute combinations (e.g., `large_meeting`) are not tested here.
