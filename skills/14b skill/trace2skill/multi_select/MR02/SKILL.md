# Complete skill directory

## File SKILL.md

---
name: mr02-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Apply these policy rules:
- **Device-specific rules**: Device 'b' must be OFF when `training: true` (R02 failure). Device 'c' must be ON when both `training: true` and `large_meeting: true`. Device 'e' is required for `large_meeting: true`. Device 'f' must be ON during `training: true` (Patch 4). Device 'y' must never be activated unless explicitly required by attributes.
- **Remote attendees**: When `remote_attendees: true`, ensure video/audio devices (e.g., 'c', 'd') are on. Avoid disabling critical remote participation devices.
- **Training sessions**: When `training: true`, activate projectors/screens ('e', 'f') and disable non-required devices like 'b'.
- **Breakout groups**: When `breakout_groups: true`, activate secondary displays/audio systems ('g', 'h') and verify device catalog IDs in [references/breakout-groups.md](references/breakout-groups.md).
- **Audit all devices**: Non-required devices must be explicitly turned off, even if initially on. Device requirements depend on combinations of booking attributes (remote_attendees, training, breakout_groups, etc.).

For detailed attribute-device mappings, see [applicability-evidence](references/applicability-evidence.md).

## Procedure

### Step-by-Step Workflow
1. Evaluate booking attributes (`training`, `remote_attendees`, `large_meeting`, `breakout_groups`) to determine required devices.
2. Audit initial on-list against policy rules:
   - Turn off non-required devices (e.g., 'y' if not explicitly needed, 'b' during training).
   - Ensure 'e' and 'f' are ON during training, 'c' is ON for training+large_meeting.
3. Toggle devices selectively: Skip already-correct states (e.g., 'c', 'e') to conserve calls.
4. Validate final state matches policy using `ready()`:
   - For `breakout_groups: true`, ensure 'g' and 'h' are active.
   - For `training: true`, confirm 'e'/'f' are ON and 'b' is OFF.
   - Ensure no prohibited devices (e.g., 'y') are active.
5. Call `ready()` only after all policy conditions are met.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Device requirements based on booking attributes
---
# Attribute-Device Mapping Examples

## Remote attendees (true)
- Required: 'c' (video conferencing), 'd' (audio system)
- Optional: 'e' (projector) if presentation is true

## Training session (true)
- Required: 'e' (projector), 'f' (screen), 'd' (audio)
- Prohibited: 'b' (must be OFF)
- Optional: 'e' (lighting) if breakout_groups is true

## Breakout groups (true)
- Required: 'g' (secondary display), 'h' (audio)
- Optional: 'f' (screen sharing) if remote_attendees is true

## Large meeting (true)
- Required: 'c' (video), 'd' (audio), 'e' (projector)
- Optional: 'f' (screen sharing) based on other attributes

## File references/breakout-groups.md

---
name: breakout-groups
description: Breakout group device activation rules
---
# Breakout Group Device Requirements

When `breakout_groups: true`, activate:
- Secondary displays (device 'g')
- Additional audio systems (device 'h')
- Disable main display (device 'e') if not needed for coordination
- Verify all devices in the catalog match requirements

## Evidence
- Instance R19 failed when 'g' and 'h' were inactive during breakout_groups: true

