---
name: multi-select-mr11-r06
description: |
  Provisional Skill for Booking R06 with breakout-group configuration
---

### Provisional Skill for Booking R06

**Supported Rules**  
- **Devices required when `presentation=true` and `breakout_groups=true`:**  
  This configuration leverages the [reuse skill: breakout-group-device-configuration | when: breakout_groups=true | provides: breakout group device states] to ensure devices **a**, **b**, and **f** are on while **d**, **x**, and **y** are off. This resolves prior ambiguity about device requirements for this condition.

- **Exclusion of unnecessary devices:**  
  The initial state had devices `b` and `c` on. The reuse of the breakout-group-device-configuration skill ensures **b** remains on (as required) while **x** is explicitly turned off, aligning with the policy. The prior failure was due to incorrect device targeting, now corrected by the shared configuration.

**Unresolved Alternatives**  
- **Uncertain requirements for `c`:**  
  Device `c` was initially on but is not explicitly addressed by the breakout-group-device-configuration skill. Its necessity under these conditions remains unverified and requires further testing.

**Cited Evidence**  
- **Exclusion:** The failed task (`task_success=false`) and zero reward for setting `x` confirm that `x` must be off when `breakout_groups=true`.  
- **Resolution:** The reuse of breakout-group-device-configuration ensures correct device states for this condition.

**Applicability**  
This skill applies to bookings with `presentation=true`, `breakout_groups=true`, and `large_meeting=true`. It now explicitly delegates breakout-group device configuration to the breakout-group-device-configuration skill, while other attributes (e.g., `remote_attendees`, `training`) remain unaddressed.

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups=true | provides: breakout group device states]
2. Confirm all required devices are in their target states as defined by the reused skill.

## Verification
- Devices **a**, **b**, and **f** must be on (as enforced by the reused skill).
- Devices **d**, **x**, and **y** must be off (as enforced by the reused skill).
- Device **c** state remains unchanged from initial observation, pending further validation.

## Constraints / Guardrails
- This configuration applies **only** when `breakout_groups` is true.
- Other attributes (e.g., `training`, `large_meeting`) may require additional device adjustments, which are handled in separate skills.
- Device **c** is not managed by the reused skill and requires independent validation.
