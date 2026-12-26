---
name: multi-select-mr12-r01
description: |
  Provisional Skill for Device Configuration
---

### Provisional Skill for Device Configuration

**Supported Rules**  
For a training session (`training=true`) with breakout groups (`breakout_groups=true`), the required devices are:  
- **Main lighting** (`a`)  
- **Door occupancy sign** (`b`)  
- **Shared whiteboard link** (`f`)  

**Applicability**  
This configuration was validated in trajectory **R01**, where the initial request included:  
- `small group` (so `large_meeting=false`)  
- `everyone in person` (so `remote_attendees=false`)  
- `no presentation` (so `presentation=false`)  
- `breakout_groups=true`  

The successful outcome (`task_success=true`) confirms that enabling `a`, `b`, and `f` met the policy requirements for this scenario.  

**Unresolved Alternatives**  
- **Untested possibilities**: Other devices (e.g., `c` [Projector] or `e` [Lectern amplification]) might be required in different contexts involving training or breakout groups, but this example does not test them.  
- **Excluded possibilities**: The evidence rules out the necessity of `d` (Video conferencing terminal) here, as `remote_attendees=false`. Similarly, `x` (Background music) and `y` (Decorative lights) were not enabled and are not required in this case.  

**Caveats**  
A single example cannot establish universal rules. This skill applies only to the observed conditions in **R01** and may not generalize to other training scenarios with different attributes (e.g., `presentation=true` or `large_meeting=true`).
