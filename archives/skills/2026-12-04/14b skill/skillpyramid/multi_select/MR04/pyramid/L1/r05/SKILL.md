---
name: multi-select-mr04-r05
description: |
  Provisional Skill: Breakout Group Setup with Remote Attendees
---

### Provisional Skill: Breakout Group Setup with Remote Attendees

**Observed Rule:**  
When `breakout_groups` is true **and** `remote_attendees` is true, devices **d, e, f** must be turned on. Additionally, devices **a** and **b** remain on for remote attendees, while **c** is turned off (possibly a non-essential device for breakout sessions).

**Evidence from Trajectory R05:**  
- Booking attributes: `breakout_groups=true`, `remote_attendees=true`, `large_meeting=true`.  
- Final on-list: `["a", "b", "d", "e", "f"]`.  
- Device **c** was explicitly turned off (initially on), suggesting it is not required for this configuration.  
- Devices **d, e, f** were activated during the process, earning rewards, indicating they were part of the target state.  

**Untested Possibilities vs. Excluded Cases:**  
- **Untested:** Whether `large_meeting=true` independently affects device requirements (e.g., if `breakout_groups=false` but `large_meeting=true`, would `d, e, f` still be required?).  
- **Excluded:** The configuration where `breakout_groups=true` **and** `remote_attendees=false` (no remote attendees) does **not** require `d, e, f` to be on, as this case involves remote attendees.  

**Alternative Explanations:**  
- The activation of `d, e, f` might correlate with `large_meeting=true` rather than `breakout_groups=true`. However, the presence of `breakout_groups=true` in this case aligns with the need for additional devices (e.g., for splitting into groups).  
- Device **c** could be a projector or lighting control; its deactivation might be specific to breakout scenarios (e.g., reducing overhead lighting).  

## Workflow
1. Check if `breakout_groups` is true **and** `remote_attendees` is true in the booking attributes
2. If device **d** is off, turn it on using set_device("d", true)
3. If device **e** is off, turn it on using set_device("e", true)
4. [reuse skill: breakout-groups-enable-f | when: breakout_groups=true | provides: device f enabled]
5. Confirm devices **d, e** are on in the updated on-list (device **f** is guaranteed on via reused skill)
6. Ensure device **c** is off (if initially on, turn it off using set_device("c", false))

## Verification
- Device **f** must be in the on-list when `breakout_groups` is true (managed via reused skill)
- Devices **d, e** must be explicitly turned on in this skill's workflow
- Device **c** must be off for this configuration
- No other device state changes are required for this specific rule

## Constraints / Guardrails
- This rule only applies when `breakout_groups` is true **and** `remote_attendees` is true
- Device **f** activation is delegated to the breakout-groups-enable-f skill
- Other attributes (presentation, training, large_meeting) do not affect this specific requirement
- This capability should be reused in skills that handle breakout group configurations

## Output
Devices **d, e, f** must be on when breakout groups are enabled and remote attendees are present, with **f** managed via the reused skill. Device **c** must be off for this configuration, as confirmed by the final on-list.
