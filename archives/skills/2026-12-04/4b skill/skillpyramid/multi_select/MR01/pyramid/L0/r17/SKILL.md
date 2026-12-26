---
name: multi-select-mr01-r17
description: |
  **Provisional Skill: Setup Policy for Large Meetings with Remote Attendees and Presentations**
---

**Provisional Skill: Setup Policy for Large Meetings with Remote Attendees and Presentations**  
The observations confirm that when a booking has `large_meeting: true`, `remote_attendees: true`, and `presentation: true`, the policy requires **all devices** (a, b, c, d, e) to be on. The initial state (c, e on) was incomplete, so the steps turned on a, b, d to match the target.  

**Supported Rules**:  
- **Large meetings (true)** mandate all devices to be on.  
- **Remote attendees (true)** and **presentation (true)** align with the need for full device activation.  
- **Breakout_groups: false** does not override the policy, as no devices are affected by this attribute in this case.  

**Untested Possibility**:  
If `breakout_groups: true` were active, the policy might require some devices to be off, but this scenario is untested.  

**Evidence Rules Out**:  
- The policy does not require devices to be off in this case, as all devices are on in the final state.  
- The `training: false` attribute does not influence device states here, as the task was a meeting, not a training session.  

**Alternative Explanations**:  
- The policy could be triggered by a combination of `large_meeting` and `remote_attendees`, but the exact mapping to devices (a, b, d) remains unresolved.  
- The initial on list (c, e) may reflect a default state, but the policy overrides it based on the booking attributes.  

**Trajectory Cited**: R17 (steps 1–4, final on-list: [a, b, c, d, e]).
