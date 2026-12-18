---
name: multi-select-mr07-r11
description: |
  Skill: Device Requirements for Training with Breakout Groups using shared mappings
---

### Skill: Device Requirements for Training with Breakout Groups using shared mappings  
**Rules:**  
[reuse skill: attribute-to-device-mappings | when: training = true | provides: e, c]  
[reuse skill: attribute-to-device-mappings | when: breakout_groups = true | provides: f]  

**Applicability:**  
This trajectory establishes that for a training session (`training = true`) with breakout groups (`breakout_groups = true`), the devices `e`, `c`, and `f` are required via shared mappings. The evidence (rewarded steps) confirms these devices were enabled in the correct order and validated by the `ready()` call.  

**Unresolved Alternatives:**  
- The role of `large_meeting` (small group in this case) is not explicitly tied to these devices, but the policy allows for up to two attributes per device. Further examples are needed to confirm if `large_meeting` affects lighting or other devices.  
- The inclusion of `b` (door occupancy sign) for training sessions may depend on additional context (e.g., room management policies), which is not explicitly addressed in the trajectory.  

**Excluded Possibilities:**  
- `d` (Video conferencing terminal) and `a` (Main lighting) are not required here, as `remote_attendees = false` and `presentation = false`.  
- `x` (Background music) and `y` (Decorative lights) are not required, as they are not linked to the attributes in this scenario.  

**Citation:**  
Trajectory `R11` shows `e`, `c`, and `f` enabled with rewards, and `ready()` succeeds. Observations rule out `d`, `a`, `b`, `x`, and `y` for this configuration.
