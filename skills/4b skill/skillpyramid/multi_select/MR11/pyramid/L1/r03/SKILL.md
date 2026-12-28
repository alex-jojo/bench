---
name: multi-select-mr11-r03
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes that for a booking with `large_meeting=true`, `remote_attendees=true`, `presentation=true`, and `breakout_groups=true`, the required devices are **projector (c)**, **video conferencing terminal (d)**, and **shared whiteboard link (f)**. The enabled device **main lighting (a)** is untested and likely unnecessary, as the policy does not explicitly require it for these conditions.  

**Supported Rules:**  
- **Projector (c):** Required for a presentation.  
- **Video conferencing terminal (d):** Required for remote attendees.  
- **Shared whiteboard link (f):** Required for breakout groups.  
- **Main lighting (a):** Unproven necessity; enabled in the trajectory but not explicitly mandated by attributes.  

**Excluded Possibility:**  
The presence of **main lighting (a)** in the on-list rules out its inclusion as a required device for this instance, as the final on-list (with `a`, `c`, `d`, `f`) failed the task, indicating an extra device.  

**Unresolved Alternative:**  
Whether **main lighting (a)** is always required for meetings remains unconfirmed by the evidence, as the policy does not explicitly tie it to any attribute.  

**Trajectory Evidence:**  
- **ID R03, Step 1:** Enabled `f` (shared whiteboard link) for breakout groups.  
- **ID R03, Step 2:** Enabled `a` (main lighting), which is not explicitly required by attributes.  
- **ID R03, Step 3:** Enabled `c` (projector) for presentation.  
- **ID R03, Step 4:** Enabled `d` (video conferencing) for remote attendees.  
- **Outcome:** Task failed due to extra device `a`.  

**Conclusion:**  
The correct required devices are `c`, `d`, and `f`. The inclusion of `a` was an error, as it is not tied to any attribute in the request.

# Multi-Select MR11 R03

## Purpose
Provides a reusable setup for determining required devices based on booking attributes, ensuring adherence to the fixed setup policy.

## When to Use
When large_meeting is true, remote_attendees is true, presentation is true, and breakout_groups is true.

## Inputs / Expected Context
- large_meeting: true
- remote_attendees: true
- presentation: true
- breakout_groups: true

## Workflow
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]
[reuse skill: multi-select-mr11-r03 | when: large_meeting=true and remote_attendees=true and presentation=true and breakout_groups=true | provides: c, d, f]

## Verification
Confirm that the on-list contains exactly `c`, `d`, and `f` without any extraneous devices like `a`.

## Constraints / Guardrails
- Do not enable `a` unless explicitly required by attributes.
- Ensure `d` is enabled for remote attendees.
- Ensure `f` is enabled for breakout groups.
- Avoid enabling `b` or `e` unless required by other attributes.

## Output
Expected result: `c`, `d`, and `f` enabled in the on-list with no extra devices.
