---
name: multi-select-mr09-r01
description: |
  Skill: Device Requirements for Large Meetings with Remote Attendees (reusing foundational large-meeting setup)
---

### Skill: Device Requirements for Large Meetings with Remote Attendees  
**Supported Rules:**  
- **Video conferencing terminal (d)** is required when `remote_attendees = true` (confirmed by trajectory R01).  
- Reuses **Main lighting (a)** and **Door occupancy sign (b)** from the foundational large-meeting setup.  

**Applicability:**  
These rules apply when:  
- `large_meeting = true`  
- `remote_attendees = true`  
- `presentation = false`  
- `training = false`  
- `breakout_groups = false`  

**Unresolved Alternatives:**  
- The role of **door occupancy sign (b)** is not explicitly tied to any attribute in the policy, but its inclusion in R01 suggests it may be a default requirement for large groups.  
- **Projector (c)** was not enabled in R01, but its exclusion is supported by `presentation = false`. However, alternative scenarios with `presentation = true` might require it.  

**Evidence Cited:**  
- Trajectory R01 enabled `a`, `b`, and `d` for a large meeting with remote attendees, resulting in a successful outcome.  
- No reward was given for enabling `c` (projector), aligning with `presentation = false`.  
- The policy’s fixed setup rules prioritize device activation based on attributes, with `large_meeting` and `remote_attendees` as key triggers.  

**Excluded Possibilities:**  
- **Shared whiteboard link (f)** and **lectern amplification (e)** are not required here, as `training = false` and `breakout_groups = false`.  
- **Background music (x)** and **decorative lights (y)** are not tied to any attributes in this case.  

[reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: a, b]

**Workflow:**  
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: a, b]  
2. If `remote_attendees = true`, enable **Video conferencing terminal (d)**.  
3. Do not enable other devices (e.g., `c`, `e`, `f`, `x`, `y`) unless explicitly required by additional attributes.  

**Verification:**  
- Confirm `a` and `b` are enabled via the foundational setup.  
- Ensure `d` is enabled if `remote_attendees = true`.  
- Validate no unnecessary devices are included (validated by reward system in historical records).  

**Constraints / Guardrails:**  
- Only applies when `large_meeting = true` and `remote_attendees = true`.  
- Does not override or conflict with other attribute-specific rules (e.g., `presentation = true` may require additional devices).  

**Output:**  
- `a` (Main lighting) and `b` (Door occupancy sign) enabled via foundational setup.  
- `d` (Video conferencing terminal) enabled if `remote_attendees = true`.
