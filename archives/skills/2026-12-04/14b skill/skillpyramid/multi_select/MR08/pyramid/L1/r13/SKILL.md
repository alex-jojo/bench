---
name: multi-select-mr08-r13
description: |
  Provisional Skill for Room Setup with Breakout Group Device Handling
---

### Provisional Skill for Room Setup with Breakout Group Device Handling

**Supported Rule:**  
When **training** is true and **breakout_groups** is true, the following devices must be on: **a, b, c, d, e**. Device **y** must be off. Device **f** is managed via a reusable rule for breakout groups.

**Applicability:**  
This rule applies to the observed booking where:  
- `training: true`  
- `breakout_groups: true`  
- `presentation: true` (but not explicitly linked to device states in this case)  
- `remote_attendees: false`  
- `large_meeting: false`  

**Evidence:**  
- The final on-list after successful setup included **a, b, c, d, e** (all turned on during the episode) and excluded **y** (explicitly turned off).  
- Device **f** was confirmed on via the [reuse skill: breakout-groups-device-f-on | when: breakout_groups=true | provides: device f on].  
- No other attributes (e.g., `presentation`, `large_meeting`) were explicitly tied to device states in this case.  

**Unresolved Alternatives:**  
- **Untested Possibilities:**  
  - Whether `presentation: true` alone or in combination with other attributes (e.g., `training`) affects device states.  
  - Whether `breakout_groups: true` alone (without `training`) would require the same device configuration.  

- **Excluded Possibilities:**  
  - The initial state (with `y` on) was explicitly overridden, ruling out a scenario where `y` remains on under these conditions.  
  - The absence of `remote_attendees: true` or `large_meeting: true` in this case does not confirm their impact on device states.  

**Caveats:**  
This rule is provisional and based on a single episode. A single example cannot establish an "always" or "never" rule. Further data is needed to confirm or refine this pattern.  

**Trajectory ID:** R13  
**Observation:** Final on-list `["a","b","c","d","e","f"]` after turning off `y` and enabling others.

## Workflow
1. Check if `training` is true and `breakout_groups` is true in the current booking.
2. If true, ensure devices **a, b, c, d, e** are turned on.
3. [reuse skill: breakout-groups-device-f-on | when: breakout_groups=true | provides: device f on]
4. Explicitly turn off device **y**.
5. Confirm final on-list includes **a, b, c, d, e, f** and excludes **y**.

## Verification
- Devices **a, b, c, d, e** must be present in the final on-list when `training` and `breakout_groups` are true.
- Device **f** must be present in the final on-list via the breakout groups rule.
- Device **y** must be excluded from the final on-list.
- Task success depends on all conditions being met.

## Constraints / Guardrails
- This rule applies **only** when `training: true` and `breakout_groups: true`.
- Device **f** is managed separately via [reuse skill: breakout-groups-device-f-on | when: breakout_groups=true | provides: device f on].
- Explicitly turning off **y** is required regardless of other attributes.
- Does not override other device rules for other attributes.
- No effect if `training` or `breakout_groups` is false.
