---
name: multi-select-mr03-r04
description: |
  Skill: Training with Breakout Groups and Large Meeting using reusable device rules
---

### Skill: Training with Breakout Groups and Large Meeting  
**Supported Rules:**  
- [reuse skill: device-requirements-based-on-attribute-specific-triggers | when: training = true | provides: attribute-driven device configuration]  
- **Enable `d` (Video conferencing terminal)**: Required for training sessions regardless of remote attendance, as confirmed by successful trajectory inclusion.

**Excluded Possibility:**  
- **`d` (Video conferencing terminal)** is not strictly tied to `remote_attendees = false` but remains enabled as a policy exception for training sessions.

**Unresolved Alternative:**  
- The inclusion of `d` may reflect an untested policy rule requiring video conferencing for all training sessions, independent of remote attendance.

**Citation:**  
- Trajectory `R04` confirms `d` as part of the required devices for training sessions, indicating it is a policy exception or additional requirement beyond attribute-based rules.
