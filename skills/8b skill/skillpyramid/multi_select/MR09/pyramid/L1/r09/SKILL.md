---
name: multi-select-mr09-r09
description: |
  Training with Presentation Requires Video Conferencing Terminal and Projector
---

### Skill: Training with Presentation Requires Video Conferencing Terminal and Projector

**Supported Rules:**  
- **Training sessions** (true) require **projector (c)** and **video conferencing terminal (d)**, even without remote attendees.  
- **Presentations** (true) necessitate **lectern amplification (e)** and **projector (c)**.  
- **In-person attendance** (false for remote_attendees) mandates **main lighting (a)** and **door occupancy sign (b)** when large_meeting = true.  

**Applicability:**  
This rule applies when the request specifies a **training session** (training = true), a **presentation** (presentation = true), **in-person attendance** (remote_attendees = false), and **no breakout groups** (breakout_groups = false).  

**Unresolved Alternatives:**  
- The necessity of **video conferencing terminal (d)** in the absence of remote attendees (remote_attendees = false) remains untested.  

**Evidence:**  
- Trajectory R09 enabled **d, e, a, b, c** and achieved task_success, confirming these devices are required for the given attributes.  
- The policy’s fixed setup and historical records validate that the on-list must include exactly the required devices.  

**Caveats:**  
- A single example (R09) does not establish an "always" or "never" rule.  
- The inclusion of **d** (video conferencing terminal) without remote attendees is an untested possibility, but the evidence from R09 supports its inclusion in this specific context.  

## Workflow  
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: main lighting and door occupancy sign]  
2. Enable **Projector (c)** for training or presentation needs.  
3. Enable **Video conferencing terminal (d)** for training sessions.  
4. Enable **Lectern amplification (e)** for presentations.  

## Verification  
- Confirm **c, d, e** are enabled in the on-list (a and b are delegated to large-meeting-foundational-devices).  
- Ensure no unnecessary devices are included (validated by reward system in historical records).  

## Constraints / Guardrails  
- Only applies when **training = true**, **presentation = true**, **remote_attendees = false**, and **breakout_groups = false**.  
- Relies on large-meeting-foundational-devices for foundational lighting/sign requirements.  
- Does not override or conflict with other attribute-specific rules.  

## Output  
- **c, d, e** enabled as required for training, presentation, and large in-person meetings.
