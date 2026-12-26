---
name: multi-select-mr07-r11
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Device y must be on when remote_attendees is true**.  

**Established Conditions**:  
- The booking has `remote_attendees: true`, and the final on-list excludes device `y`.  
- The initial on-list included `y`, but it was explicitly turned off in the steps, leading to `task_success: false`.  
- The policy requires devices to be on based on attributes. Since `remote_attendees` is true, device `y` (likely a remote access or webcam device) must be on.  

**Tested Possibility**:  
- The steps turned `y` off, which is ruled out by the evidence (final on-list lacks `y` and `task_success` is false).  

**Untested Possibility**:  
- `y` might not be required if `remote_attendees` were false. However, the booking explicitly states `remote_attendees: true`, so this scenario is excluded.  

**Alternative Explanation**:  
- The initial on-list included `y`, but the steps turned it off. This could be a mistake, but the policy does not specify that devices must remain in their initial state. The final on-list must align with the attributes, not the starting state.  

**Unresolved Case**:  
- The policy’s exact mapping of attributes to devices (e.g., whether `y` is tied to `remote_attendees`) is not fully clarified by the evidence. Other devices (e.g., `f`) were also turned off, but their necessity is ambiguous.
