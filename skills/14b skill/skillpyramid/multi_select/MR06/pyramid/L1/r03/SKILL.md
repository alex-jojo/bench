---
name: multi-select-mr06-r03
description: |
  Provisional Skill for Instance R03 with Reused Device Logic
---

### Provisional Skill for Instance R03

**Supported Rules**  
- **Applicability** remains unchanged for scenarios where:  
  - `large_meeting = true` (group is large),  
  - `presentation = true` (a presentation is planned),  
  - `remote_attendees = false` (all attend in person),  
  - `training = false` (no training session),  
  - `breakout_groups = false` (group remains together).  

**Device Enablement**  
[reuse skill: device-enablement-attributes | when: large_meeting=true, presentation=true, remote_attendees=false | provides: enables a, b, c per attribute rules]

**Unresolved Alternatives**  
- **Excluded**:  
  - **Video conferencing terminal (d)** and **decorative lights (y)** remain excluded per observed reward 0 in R03.  
  - **Lectern amplification (e)** and **shared whiteboard link (f)** are not required under these conditions (training=false, breakout_groups=false).  

**Evidence**  
- **Inclusion**: Original rewards for a, b, c confirm their necessity.  
- **Exclusion**: No reward for d or y confirms they are unnecessary.  
- **Failure**: Final `ready()` failure in R03 was due to extra devices (d, y) being enabled, now prevented by reuse reference.  

**Verification**  
- Confirm the on-list matches device-enablement-attributes' output for the given attributes.  
- Ensure no untested devices (e, f, d, y) are enabled under these conditions.  

**Constraints / Guardrails**  
- Relies entirely on device-enablement-attributes for device logic.  
- Does not handle untested scenarios (e.g., `a` for small meetings, `f` for non-breakout groups).  

**Output**  
A complete on-list of enabled device IDs (`a`, `b`, `c`) derived from attribute rules, ready for final confirmation.
