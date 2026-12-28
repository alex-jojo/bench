---
name: multi-select-mr08-r04
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**  
- **Remote attendees (true):** Requires **video conferencing terminal (d)**.  
- **Presentation (true):** Requires **projector (c)** and **lectern amplification (e)**.  
- **Large meeting (true):** Requires **main lighting (a)**.  

**Excluded Devices:**  
- **Door occupancy sign (b):** Enabled but not required (reward 0 for unnecessary device).  
- **Background music (x):** Enabled but not required (no attribute directly links to it).  
- **Decorative lights (y):** Enabled but not required (no attribute directly links to it).  

**Unresolved Alternatives:**  
- **Shared whiteboard link (f):** Not mentioned in the request, but could be required for a presentation. Evidence does not confirm this.  
- **Background music (x):** May be required for a presentation, but the reward for enabling it (0) suggests it is not.  

**Applicability:**  
The trajectory enabled **d, c, e, a** (required devices) but also included **b, x, y** (unnecessary). The final `ready()` call failed because the on-list included extra devices, indicating that **only d, c, e, a** are required.  

**Untested Possibility:**  
The need for **background music (x)** or **decorative lights (y)** remains unresolved. These devices were enabled but not explicitly required by the attributes.  

**Final On-List (Failed):**  
`["a", "b", "c", "d", "e", "x", "y"]` (7 devices; correct list should have 4).

# Attribute-to-Device Mapping Integration

## Purpose  
This skill provides a generalized method to determine which devices are required, untested, or excluded based on the five meeting attributes (presentation, remote_attendees, training, large_meeting, breakout_groups). It delegates the core logic to the shared skill for consistent device selection.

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
1. [reuse skill: attribute-to-device-mapping | when: presentation, remote_attendees, training, large_meeting, breakout_groups | provides: device selection based on attributes]  
2. **Exclusion logic**:  
   - Disable devices not tied to attributes (e.g., door occupancy sign (b), background music (x), decorative lights (y)).  
   - Exclude devices if attributes explicitly negate them (e.g., projector (c) if presentation is false).  
3. **Validation**: Ensure the final on-list contains only devices directly required by the attributes.  

## Verification  
- Confirm the on-list matches exactly the devices required by the attributes.  
- Reject any untested additions (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
