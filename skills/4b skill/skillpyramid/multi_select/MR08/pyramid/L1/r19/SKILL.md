---
name: multi-select-mr08-r19
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**  
- **Large meeting (true):** [reuse skill: attribute-to-device-mapping | when: large_meeting is true | provides: Main lighting (a) and Door occupancy sign (b)]  
- **Breakout groups (true):** [reuse skill: attribute-to-device-mapping | when: breakout_groups is true | provides: Shared whiteboard link (f) and Lectern amplification (e)]  

**Evidence for Inclusion:**  
- **Main lighting (a):** Enabled in the trajectory, consistent with large_meeting.  
- **Door occupancy sign (b):** Enabled, aligns with large_meeting.  
- **Shared whiteboard link (f):** Enabled, supports breakout_groups.  
- **Lectern amplification (e):** Enabled, supports breakout_groups.  

**Evidence for Exclusion:**  
- **Decorative lights (y):** Enabled in the trajectory but not required by any fact (no mention of aesthetics or ambient lighting in the request). This extra device caused the task failure.  

**Unresolved Alternatives:**  
- **Video conferencing terminal (d):** Not required (remote_attendees is false) but untested.  
- **Background music (x):** Not required (no mention of audio in the request) but untested.  

**Conclusion:**  
The required devices are **a, b, f, e**. The inclusion of **y** (decorative lights) was unnecessary and led to task failure. The policy requires devices based on the five attributes, and the trajectory’s error highlights the need to avoid untested additions.

# Attribute-to-Device Mapping Integration  

## Purpose  
This skill delegates device selection logic to the attribute-to-device-mapping skill, ensuring consistent and policy-aligned device enablement based on meeting attributes.  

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
1. **Attribute evaluation**:  
   - [reuse skill: attribute-to-device-mapping | when: large_meeting is true | provides: Main lighting (a), Door occupancy sign (b)]  
   - [reuse skill: attribute-to-device-mapping | when: breakout_groups is true | provides: Shared whiteboard link (f), Lectern amplification (e)]  
2. **Exclusion logic**:  
   - Disable devices not tied to attributes (e.g., door occupancy sign (b), background music (x), decorative lights (y)).  
   - Exclude devices if attributes explicitly negate them (e.g., projector (c) if presentation is false).  
3. **Validation**: Ensure the final on-list matches exactly the devices required by the attributes.  

## Verification  
- Confirm the on-list matches exactly the devices required by the attributes.  
- Reject any untested additions (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
