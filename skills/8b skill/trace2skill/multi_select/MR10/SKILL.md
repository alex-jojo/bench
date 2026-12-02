# Complete skill directory

## File SKILL.md

---
name: mr10-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **Device a** (main display): ALWAYS ON for large_meetings
- **Device b** (audio): ON for remote_attendees=true; must stay ON if already active
- **Device c** (display): ON when large_meeting=true AND training=true
- **Device d** (extra display): ON only when breakout_groups=true; OFF otherwise
- **Device e** (camera): ON for presentation=true; OFF for large_meeting=true unless breakout_groups=true
- **Device f** (audio): ON for training=true; remains ON if already active
- **Device y** (projector): ON for large_meeting=true or remote_attendees=true; must stay ON if already active
- **Device x** (microphone): ON for remote_attendees=true; OFF when breakout_groups=true
- **Device z** (training screen): ON for training=true and breakout_groups=false

⚠️ **Critical Rule**: Devices in correct initial state must remain unchanged unless policy explicitly requires modification.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. **Verify initial states**: Confirm every device's current state from the booking observation. Preserve devices already in target states (critical rule).
2. **Check attributes**: Evaluate presentation, training, large_meeting, remote_attendees, breakout_groups.
3. **Adjust devices**: Set devices one at a time based on:
   - For large_meeting=true and training=true: ensure 'c', 'f', 'y' are ON
   - For remote_attendees=true: keep 'y' on, enable 'b' (audio), activate 'x' (microphone)
   - For breakout_groups=true: activate 'd' (extra display), disable 'x' and 'y'
   - For training=true: ensure 'a', 'b', 'd', 'e', 'z' are ON; disable 'f' and 'y'
   - For large_meeting=false: turn off 'd' (extra display)
4. **Final verification**: Confirm all required devices are on, others off. Call `ready()` only when final on-list matches policy.

🔗 See [applicability-evidence.md](references/applicability-evidence.md) for detailed device-attribute mappings.


## File references/applicability-evidence.md

## Device Applicability Examples
- Training + Breakout Groups: Devices y (projector), e (camera), z (screen) must be on; x and f off.
- Training only: Device y (projector), d (display), e (camera), z (screen) required.
- Remote attendees: Device b (audio), x (microphone), y (projector) must be on; d and f off.
- Breakout groups: Devices d (display) on; x and y off; e and z on if training.

### Validation Checklist
- Cross-check device states against attributes.
- Confirm no initially correct device is left unadjusted.
- Final state must match policy rules strictly.

