---
name: multi-select-mr04-r20
description: |
  Skill: Device Enablement Based on Meeting Attributes with Main Lighting Reuse
---

### Skill: Device Enablement Based on Meeting Attributes with Main Lighting Reuse

**Purpose**  
Enables meeting-specific devices based on attributes like `presentation`, `remote_attendees`, and `large_meeting`, while reusing the universal main lighting activation.

**When to Use**  
When a meeting requires device enablement based on attributes such as `presentation`, `remote_attendees`, or `large_meeting`.

**Inputs / Expected Context**  
- `presentation` (boolean): Indicates if a presentation is planned.  
- `remote_attendees` (boolean): Indicates if attendees will join remotely.  
- `large_meeting` (boolean): Indicates if the group is described as large.  

**Workflow**  
1. [reuse skill: main-lighting-enabling | when: any meeting | provides: baseline lighting]  
2. If `presentation` is true:  
   - Enable device `c` (Projector).  
3. If `remote_attendees` is true:  
   - Enable device `d` (Video conferencing terminal).  
4. If `presentation` and `large_meeting` are both true:  
   - Enable device `e` (Lectern amplification).  
5. Confirm all enabled devices via system status check.  

**Verification**  
- Main lighting (a) must be enabled via the `main-lighting-enabling` skill.  
- Projector (c) must be enabled when `presentation` is true.  
- Video conferencing terminal (d) must be enabled when `remote_attendees` is true.  
- Lectern amplification (e) must be enabled when both `presentation` and `large_meeting` are true.  

**Constraints / Guardrails**  
- Main lighting (a) is always enabled via the shared skill and cannot be omitted.  
- No device depends on more than two attributes, as per the policy.  
- The `door occupancy sign` (b) remains an untested possibility and is not explicitly tied to any attribute.  

**Output**  
The on-list must include devices `a` (Main lighting), `c` (Projector), `d` (Video conferencing terminal), and `e` (Lectern amplification) as required by the meeting attributes.
