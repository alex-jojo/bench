---
name: multi-select-mr02-r17
description: |
  Skill: Device Activation for Large Meetings
---

### Skill: Device Activation for Large Meetings  
**Rule**: When `large_meeting` is true, all devices (`a`, `b`, `c`, `d`, `e`) must be on.  
**Applicability**: This rule applies specifically to scenarios where `large_meeting` is true, regardless of other attributes (e.g., `presentation`, `remote_attendees`).  
**Evidence**:  
- In trajectory **R17**, `large_meeting` was true, and the final on-list included all devices (`a`, `b`, `c`, `d`, `e`). The steps required turning on devices not initially active (`a`, `b`, `d`), confirming the target state for `large_meeting` involves all devices.  
- The reward points (1 per correct switch) validate that these devices were correctly set to their target states.  

**Unresolved Alternatives**:  
- **Possibility**: Other attributes (e.g., `presentation` or `remote_attendees`) might influence device states, but this example does not provide evidence to confirm or refute this.  
- **Excluded**: The evidence rules out scenarios where only a subset of devices is required for `large_meeting`. The success of the task depends on all devices being on, as demonstrated by the final on-list.  

**Caveat**: This rule is provisional and applies only to the observed conditions. Further examples are needed to generalize to other attribute combinations.
