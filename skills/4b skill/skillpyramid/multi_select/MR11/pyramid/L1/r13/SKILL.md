---
name: multi-select-mr11-r13
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**  
- **Presentation (true):** Requires **Projector (c)** and **Shared whiteboard link (f)**.  
- **Large meeting (true):** Requires **Main lighting (a)** and **Door occupancy sign (b)**.  
- **Breakout groups (true):** No explicit device requirement in the policy; **Video conferencing terminal (d)** is untested and not enabled.  
- **Lectern amplification (e):** Required for the presentation.  

**Evidence for Inclusion:**  
- **Projector (c)** and **Shared whiteboard link (f)** are enabled and tied to the presentation.  
- **Main lighting (a)** and **Door occupancy sign (b)** are enabled and align with the large meeting.  
- **Lectern amplification (e)** is enabled and supports the presentation.  

**Evidence for Exclusion:**  
- **Decorative lights (y)** is enabled but not required, as the task failed due to an extra device.  
- **Video conferencing terminal (d)** is not enabled, and the policy does not mandate it for breakout groups when remote_attendees is false.  

**Unresolved Alternatives:**  
- **Background music (x)** is not enabled and not required by the attributes.  
- **Video conferencing terminal (d)** could be required for breakout groups, but the policy does not confirm this.  

**Final On-List (Failed):**  
`["a", "b", "c", "e", "f", "y"]` (includes **y**, which is untested and unnecessary).  

**Conclusion:**  
The required devices are **c, f, e, a, b**. The inclusion of **y** caused the failure, and **d** remains untested.

# Training with Large Meeting Fixed Devices

## Purpose
Provides a reusable setup for training sessions with large meetings, ensuring essential devices are always enabled.

## When to Use
When training is true, large_meeting is true, and breakout_groups is false.

## Inputs / Expected Context
- training: true
- large_meeting: true
- breakout_groups: false

## Workflow
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]  
[reuse skill: presentation-requirements | when: presentation=true | provides: c, f]  
[check condition: breakout_groups=false | if true, enable d; else, disable d]  
[check condition: remote_attendees=false | if true, disable y; else, enable y]  

## Verification
- Confirm devices a, b, c, e are enabled when training=true, large_meeting=true, and breakout_groups=false.  
- Verify projector (c) and shared whiteboard link (f) are enabled when presentation=true.  
- Ensure video conferencing terminal (d) is disabled when breakout_groups=false.  
- Validate decorative lights (y) are disabled when remote_attendees=false.  

## Constraints / Guardrails
- Only enable devices explicitly required by the attributes.  
- Do not enable untested devices like y unless remote_attendees is true.  
- Breakout groups (d) are only enabled if breakout_groups is true.  

## Output
Expected device configuration based on the provided attributes and policies.
