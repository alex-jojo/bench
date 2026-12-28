---
name: multi-select-mr08-r16
description: |
  Skill Output
---

### Skill Output

**Provisional Skill:**  
The required devices for the booking are **projector (c)**, **lectern amplification (e)**, **shared whiteboard link (f)**, and **main lighting (a)**. The **video conferencing terminal (d)** is an untested possibility that may or may not be required, as the evidence does not definitively confirm its necessity given the conditions (remote_attendees is false, breakout_groups is true, but no explicit policy links d to breakout groups).  

**Supported Rules:**  
1. **Training (true)**: Requires projector (c) and whiteboard (f) for presentation and collaboration.  
2. **Presentation (true)**: Requires lectern amplification (e) for audio support.  
3. **Breakout groups (true)**: Suggests shared whiteboard link (f) for group collaboration.  
4. **Small group (large_meeting is false)**: Implies no need for video conferencing (d), as remote_attendees is false.  

**Excluded Possibility:**  
The **video conferencing terminal (d)** is ruled out by the condition that **remote_attendees is false**, as the policy does not mandate d for in-person breakout groups.  

**Unresolved Alternative:**  
The **main lighting (a)** is included but not explicitly required by any fact. Its necessity could depend on venue-specific policies not provided in the reference material.  

**Trajectory Evidence:**  
- Enabled devices: `d`, `e`, `a`, `c`, `f` (step 5).  
- Final `ready()` call failed (`task_success`: false), suggesting an extra or unnecessary device (e.g., `d`) was included.  

**Conclusion:**  
The correct required devices are `c`, `e`, `f`, and `a`. The inclusion of `d` in the trajectory is an untested possibility that caused the failure.

# Attribute-to-Device Mapping Integration

## Purpose  
This skill provides a generalized method to determine which devices are required, untested, or excluded based on the five meeting attributes (presentation, remote_attendees, training, large_meeting, breakout_groups). It delegates device selection logic to the `attribute-to-device-mapping` skill for consistent and policy-compliant results.

## When to Use  
- When attributes directly influence device requirements.  
- When a skill needs to delegate device selection logic based on factual conditions.  

## Inputs / Expected Context  
- **presentation**: Boolean (true/false).  
- **remote_attendees**: Boolean (true/false).  
- **training**: Boolean (true/false).  
- **large_meeting**: Boolean (true/false).  
- **breakout_groups**: Boolean (true/false).  

## Workflow  
1. [reuse skill: attribute-to-device-mapping | when: attributes are evaluated | provides: device selection based on five meeting attributes]  
2. Validate the on-list against the mapping skill's output to ensure no extras or untested additions.  

## Verification  
- Confirm the on-list matches exactly the devices required by the attributes.  
- Reject any untested additions (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
