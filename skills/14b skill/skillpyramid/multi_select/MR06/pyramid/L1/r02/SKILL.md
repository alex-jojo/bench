---
name: multi-select-mr06-r02
description: |
  Provisional Skill for Instance R02 with atomic device enablement delegation
---

### Provisional Skill for Instance R02 with Atomic Device Enablement

**Supported Rules (Established by Observations):**  
- **Device `d` (Video conferencing terminal)** is required when **remote_attendees** is true.  
- **Device `c` (Projector)** is required when **presentation** is true.  
- **Device `f` (Shared whiteboard link)** is required when **breakout_groups** is true.  
- **Device `e` (Lectern amplification)** is required when **presentation** or **training** is true.  
- **Device `a` (Main lighting)** and **device `b` (Door occupancy sign)** are required in this specific case, but their triggers are unresolved (may depend on **training**, **presentation**, or **breakout_groups**).  

**Unresolved Alternatives:**  
- The inclusion of **device `a`** and **device `b`** is not definitively tied to any single attribute (e.g., `a` might be required for **training**, while `b` might be required for **breakout_groups** or **remote_attendees**).  
- Other combinations of attributes (e.g., **large_meeting** or **non-training** sessions) are untested and could alter device requirements.  

**Excluded Possibilities:**  
- No evidence supports **device `x` (Background music)** or **device `y` (Decorative lights)** being required in this scenario.  

**Trajectory Evidence:**  
- In **R02**, the successful final on-list included devices `a`, `b`, `c`, `d`, `e`, and `f` under conditions: **training=true**, **presentation=true**, **remote_attendees=true**, **breakout_groups=true**, **large_meeting=false**.  
- Rewards were granted for enabling these devices, confirming their inclusion in the required set for this case.  

**Note:** A single example cannot establish universal rules. Alternative explanations (e.g., `a` or `b` being required for other attributes) remain plausible.

## Workflow
1. [reuse skill: device-enablement-attributes | when: any of the booking attributes (remote_attendees, presentation, breakout_groups, large_meeting, training) are true | provides: atomic device enablement based on attribute triggers]
2. Confirm no other devices are enabled unless explicitly required by the atomic device enablement rules.
3. Verify the on-list matches the exact set of enabled devices derived from the attributes.

## Verification
- Ensure devices are enabled **only** when their corresponding attribute is true via the atomic skill.  
- Confirm the on-list matches the exact set of enabled devices derived from the attributes through the atomic skill.  

## Constraints / Guardrails
- This skill delegates device enablement to the atomic skill and does not handle device disablement or interactions beyond the listed rules.  
- Each device is enabled **only** when its specific attribute is true (e.g., `d` is never enabled when `remote_attendees` is false) via the atomic skill.  
- Does not address untested scenarios (e.g., `a` for small meetings, `f` for non-breakout groups).  

## Output
A complete on-list of enabled device IDs (`d`, `c`, `f`, `a`, `b`, `e`) matching the attributes, ready for final confirmation via the atomic device enablement skill.
