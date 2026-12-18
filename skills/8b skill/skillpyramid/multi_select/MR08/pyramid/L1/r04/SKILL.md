---
name: multi-select-mr08-r04
description: |
  Skill: Device Enablement for Large Meetings with Remote Attendees and Presentations
---

### Skill: Device Enablement for Large Meetings with Remote Attendees and Presentations  
**Supported Rules**:  
- **Required Devices**: `a` (Main lighting), `b` (Door occupancy sign), `c` (Projector), `e` (Lectern amplification).  
- **Excluded Devices**: `x` (Background music), `y` (Decorative lights).  
- **Applicability**: For large meetings (`large_meeting = true`), remote attendees (`remote_attendees = true`), and presentations (`presentation = true`), the above devices are required. Training (`training = false`) and breakout groups (`breakout_groups = false`) are irrelevant here.  

**Evidence**:  
- **Inclusion**:  
  - `c` (Projector) and `e` (Lectern amplification) are enabled with reward 1, aligning with presentation needs.  
  - `a` (Main lighting) and `b` (Door occupancy sign) are enabled with reward 1, likely for visibility and room status.  
- **Exclusion**:  
  - `x` and `y` are enabled but yield reward 0, indicating they are unnecessary for this configuration.  
- **Unresolved**:  
  - The door occupancy sign (`b`) was enabled with reward 1, but its necessity is not explicitly tied to any attribute. It may be a fixed policy requirement.  

**Workflow**:  
1. [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: Video Conferencing Terminal]  
2. Enable `a` (Main lighting) when `large_meeting = true`.  
3. Enable `b` (Door occupancy sign) as a fixed policy requirement.  
4. Enable `c` (Projector) when `presentation = true`.  
5. Enable `e` (Lectern amplification) when `presentation = true`.  
6. Exclude `x` (Background music) and `y` (Decorative lights) regardless of conditions.  

**Verification**:  
- Confirm device `d` is enabled via the reused skill when `remote_attendees = true`.  
- Ensure `a`, `b`, `c`, and `e` are enabled for `large_meeting = true`, `presentation = true`, and fixed policy.  
- Verify `x` and `y` remain excluded.  

**Constraints / Guardrails**:  
- Only enables `d` through the reused skill when `remote_attendees = true`.  
- Other devices follow their individual conditions.  
- Does not override exclusions for `x` and `y`.
