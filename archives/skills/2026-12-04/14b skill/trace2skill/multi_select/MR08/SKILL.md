# Complete skill directory

## File SKILL.md

---
name: mr08-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

1. **Preserve initial correctness**: Do not alter devices already in their target state (confirmed by 0 reward on initial action).
2. **Device-specific rules based on booking attributes**:
   - **Remote attendees (remote_attendees: true)**: Device 'f' and 'y' must be OFF; device 'x' must be ON.
   - **Large meeting (large_meeting: true)**: Devices 'a' and 'b' must be ON.
   - **Training (training: true)**: Device 'd' must be OFF; devices 'c' and 'g' must be ON.
   - **Breakout groups (breakout_groups: true)**: Devices 'c', 'e', 'f', and 'd' must be ON; device 'b' must be OFF unless required by other attributes.
3. **Attribute-Device Mapping**: Refer to [applicability-evidence.md](references/applicability-evidence.md) for full device-attribute mapping and priority rules.

## Procedure

### Configuration workflow
1. Verify initial on-list against policy to identify devices already in correct states.
2. Evaluate booking attributes (presentation, remote_attendees, training, breakout_groups, large_meeting) and apply attribute-specific rules:
   - For `remote_attendees: true`, ensure 'f' and 'y' are OFF, 'x' is ON.
   - For `large_meeting: true`, ensure 'a' and 'b' are ON.
   - For `training: true`, ensure 'd' is OFF, 'c' and 'g' are ON.
   - For `breakout_groups: true`, ensure 'c', 'e', 'f', 'd' are ON, 'b' is OFF.
3. Cross-check with [applicability-evidence.md](references/applicability-evidence.md) to avoid unnecessary activations.
4. Configure devices sequentially (a → b → c → d → e → f) to prevent conflicts.
5. After each switch toggle, check reward signals to confirm state validity.
6. Call `ready()` only when all required devices match policy requirements and no conflicts exist.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Device-attribute mapping and policy rules for meeting-room setup
---
# Device Applicability Evidence

## Device State Rules

| Device | On Condition | Off Condition | Notes |
|--------|--------------|---------------|-------|
| a      | large_meeting == true | presentation == true | Required for large groups, disabled in presentations |
| b      | large_meeting == true | presentation == true | Required for large groups, disabled in presentations |
| c      | training == true OR breakout_groups == true | always | Interactive whiteboard for training/breakouts |
| d      | training == true OR breakout_groups == true | large_meeting == true AND breakout_groups == true | Presentation tools for training, disabled in large meetings with breakouts |
| e      | breakout_groups == true | always | Auxiliary screens for group activities |
| f      | remote_attendees == true | large_meeting == true | Remote connectivity, disabled in large meetings |
| g      | training == true | always | Presentation tools for training |
| x      | remote_attendees == true | always | Supports remote connectivity |
| y      | remote_attendees == true | always | Not needed for remote sessions |

## Multi-Attribute Examples
- When presentation=true AND training=true: Devices `c` must be on, `d` must be off.
- When remote_attendees=true AND breakout_groups=true: Device `d` must be off, `e` must be on.
- When large_meeting=true: Devices `a`, `b`, `f` must be on unless presentation=true.
- When breakout_groups=true: Device `e` must be on regardless of other attributes.

## Priority Rules
1. Training sessions override default states for device `c`.
2. Remote attendees require device `d` only if initially off.
3. Breakout groups require device `e` regardless of other attributes.
4. Presentation mode disables devices `a` and `b`.

