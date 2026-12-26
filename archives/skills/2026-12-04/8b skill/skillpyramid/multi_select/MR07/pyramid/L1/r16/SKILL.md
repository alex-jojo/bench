---
name: multi-select-mr07-r16
description: |
  Skill: Device Configuration for Presentation and Remote Attendees with Breakout Groups Support
---

### Skill: Device Configuration for Presentation and Remote Attendees with Breakout Groups Support

**Supported Rules:**  
When `presentation` is **true** and `remote_attendees` is **true**, the following devices must be **on**: `a`, `b`, `c`, and `d`. Devices `f` and `x` must be **off**. This is derived from trajectory **R16**, where these actions led to a successful task outcome.  

**Applicability:**  
This rule applies specifically to scenarios where both `presentation` and `remote_attendees` are true. The initial state in R16 included `d`, `f`, and `x` as on, but `f` and `x` were explicitly turned off to align with the target state.  

**Unresolved Alternatives:**  
- **Untested Possibility:** Could other attributes (e.g., `training`, `large_meeting`, `breakout_groups`) influence device states in this case? The evidence does not rule out their indirect impact, but the observed outcome aligns with the stated rules.  
- **Alternative Explanation:** The requirement for `d` might stem from `large_meeting` or `breakout_groups`, but since these are false in R16, the rule remains untested for such scenarios.  

**Evidence Cited:**  
- Trajectory **R16** shows that turning on `a`, `b`, `c`, and leaving `d` on while turning off `f` and `x` achieved a successful setup.  
- The policy’s fixed rules are validated by the final on-list matching the required devices.  

**Limitation:**  
This rule is based on a single example and cannot establish universal applicability. Other configurations may require adjustments.

## Workflow
1. [reuse skill: enable-devices-a-b-breakout-groups | when: breakout_groups: true | provides: ensures a and b are on]  
2. Check if `presentation` is true and `remote_attendees` is true.  
3. If true, ensure devices `c` and `d` are on.  
4. Turn off devices `f` and `x` if they are on.  
5. Confirm all devices match the target state before calling `ready()`.
