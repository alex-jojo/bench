---
name: multi-select-mr09-r09
description: |
  **Provisional Skill: Setup Policy for Large Meeting with Presentation**
---

**Provisional Skill: Setup Policy for Large Meeting with Presentation**  
The observations establish that for a booking with `large_meeting: true`, `presentation: true`, and `remote_attendees: false`, devices **a**, **b**, and **c** must be **on**, while **d** and **x** must be **off**. The final on-list `["a", "b", "c"]` confirms this target state after adjusting devices based on the policy.  

**Supported Rules**:  
- **Device a** is on due to `presentation: true` (projector/screen) and `large_meeting: true` (additional equipment).  
- **Device b** remains on, likely due to `large_meeting: true` (e.g., main display).  
- **Device c** is on, possibly for audio equipment or a microphone, aligned with `presentation: true`.  
- **Devices d** and **x** are off, likely due to `large_meeting: true` (no breakout groups) and `training: false` (no specialized equipment).  

**Un-tested Possibility**:  
The state of **device b** could depend on `breakout_groups: false` (no need for smaller group setups), but this is not explicitly ruled out. The policy might require `b` to stay on regardless of attributes, as it was not toggled.  

**Alternative Explanations**:  
- **Device c** might be on due to `training: false` (no training-specific equipment), but this is speculative.  
- **Device d** and **x** could be off due to `remote_attendees: false` (no remote needs), but this is not explicitly confirmed.  

**Cited Trajectory**:  
- **Trajectory ID**: The steps and final on-list (`["a", "b", "c"]`) directly validate the target state.  
- **Observation**: The `ready()` call confirms success, with no conflicting device states.  

This skill applies to bookings with `large_meeting: true` and `presentation: true`, but further evidence is needed to resolve ambiguities in device b’s state.
