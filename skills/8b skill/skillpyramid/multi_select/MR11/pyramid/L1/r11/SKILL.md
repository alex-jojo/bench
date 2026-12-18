---
name: multi-select-mr11-r11
description: |
  Skill: Device Enablement for Small In-Person Meetings with Breakout Groups using reusable attribute-based rules
---

### Skill: Device Enablement for Small In-Person Meetings with Breakout Groups

**Supported Rules**  
For a small group (large_meeting=false), in-person attendance (remote_attendees=false), no training (training=false), no presentation (presentation=false), and breakout groups (breakout_groups=true):  
- **Reuse**: [reuse skill: device-enablement-by-attribute | when: large_meeting=false, breakout_groups=true | provides: a, b, f]  

**Evidence**  
- **Enabled devices with reward 1**: `a`, `b`, `f` (correctly included in the final on-list via attribute-based activation).  
- **Enabled devices with reward 0**: `c` (unnecessary, as no presentation or training), `x` (unnecessary, no ambiance requirements).  
- **Failed outcome**: The final on-list included `c` and `x`, which were not required, leading to task failure.  

**Unresolved Alternatives**  
- **Door occupancy sign (`b`)**: While the request specifies no remote attendees, the policy may require `b` for general room readiness (e.g., signaling occupancy). However, this is not explicitly tied to any attribute in the current case.  
- **Projector (`c`)**: The policy does not explicitly link `c` to breakout groups, but the reward for enabling it was 0, confirming it is unnecessary here.  

**Trajectory Reference**  
- **R11**: Enabled `x`, `a`, `f`, `b`, `c` (incorrectly included `c` and `x`), resulting in failure.  
- **Observations**: Rewards for `a`, `b`, `f` were 1, while `c` and `x` yielded 0, confirming their inclusion/exclusion.  

**Applicability**  
This rule applies to small in-person meetings with breakout groups and no training/presentation. Unresolved cases (e.g., `b`'s necessity) depend on broader policy context not specified here.
