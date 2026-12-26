---
name: multi-select-mr06-r11
description: |
  Provisional Skill for Device Setup (Delegates to Device Enablement Attributes)
---

### Provisional Skill for Device Setup (Delegates to Device Enablement Attributes)

**Observed Rules (Supported by R11):**
- This skill now delegates device enablement logic to the [reuse skill: device-enablement-attributes | when: attribute conditions met | provides: device enablement based on booking attributes].

**Unresolved Alternatives:**
- The necessity of **main lighting (a)** and **door occupancy sign (b)** for `large_meeting` is untested in other scenarios. Alternative explanations (e.g., lighting for visibility in any meeting, door signs for security) remain plausible.
- No evidence links `training` or `large_meeting` to other devices (e.g., `x` or `y`), so their exclusion here is provisional.

**Excluded Possibilities:**
- Devices not enabled via the [reuse skill: device-enablement-attributes | when: attribute conditions met | provides: device enablement based on booking attributes] (e.g., `x`, `y`) are not required for this combination of attributes. However, this does not rule out their use in other contexts (e.g., `e` for amplification in training sessions).

**Note:** This skill applies to the specific conditions in R11. A single example cannot establish universal rules; further testing is needed to confirm applicability across all attribute combinations.

## Workflow
1. Evaluate booking attributes (`remote_attendees`, `presentation`, `breakout_groups`, `large_meeting`, `training`).
2. [reuse skill: device-enablement-attributes | when: attribute conditions met | provides: device enablement based on booking attributes] to enable devices according to the rules.
3. Confirm the on-list matches the exact set of enabled devices derived from the attributes via the reused skill.
4. Ensure no additional devices are enabled beyond those specified by the reused skill.

## Verification
- Ensure devices are enabled **only** when their corresponding attribute is true, as governed by the [reuse skill: device-enablement-attributes | when: attribute conditions met | provides: device enablement based on booking attributes].
- Confirm the on-list matches the exact set of enabled devices derived from the attributes via the reused skill.

## Constraints / Guardrails
- This skill does not handle device disablement or interactions beyond the rules managed by the [reuse skill: device-enablement-attributes | when: attribute conditions met | provides: device enablement based on booking attributes].
- Each device is enabled **only** when its specific attribute is true (e.g., `d` is never enabled when `remote_attendees` is false), as enforced by the reused skill.
- Does not address untested scenarios (e.g., `a` for small meetings, `f` for non-breakout groups).
