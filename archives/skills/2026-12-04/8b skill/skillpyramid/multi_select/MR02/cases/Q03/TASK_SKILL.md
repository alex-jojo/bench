# Meeting Room Setup with Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room with breakout groups and presentation requirements by adjusting device states according to policy rules, then confirm readiness.

## Possible Strategies
1. **Identify Required Devices**: 
   - For `breakout_groups=true`, ensure device 'a' is on (per R01) and device 'd' is off (per R01).
   - For `presentation=true`, ensure device 'a' remains on (per R11).
2. **Verify Current State**: 
   - Check if devices 'a' (required), 'd' (must be off), and others align with policy.
3. **Adjust Devices**: 
   - Turn off device 'd' if it's on.
4. **Confirm Readiness**: 
   - Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **Breakout Groups (R01)**: Device 'a' must be on; devices 'd' and 'x' must be off. 
- **Presentation (R11)**: Device 'a' must remain on. 
- **Training/Other Attributes**: Training is false, so rules from R04/R11 that depend on training (e.g., device 'b') are not triggered. 
- **Device 'e'**: Initially on; no explicit rule requires it for breakout/presentation, so leave as is unless policy mandates otherwise.

## Execution Checklist
- **Step 1**: Confirm `breakout_groups=true` and `presentation=true` from booking attributes.
- **Step 2**: Check current on-list (`a`, `b`, `d`, `e`). 
- **Step 3**: If device `d` is on, call `set_device("d", false)` to turn it off (per R01). 
- **Step 4**: Verify device `a` is on (already in initial state). 
- **Step 5**: Ensure no other devices (e.g., `f`, `y`) are on unless policy requires them. 
- **Step 6**: Call `ready()` when all required devices are on and others are off.

## Cautions
- **Unresolved Rules**: Device 'x' must be off for breakout groups, but it's not in the initial on-list. 
- **Policy Ambiguity**: Device 'e' is on initially but no rule explicitly links it to breakout/presentation. 
- **Training Dependency**: If `training` were true, device 'b' would need to be on (per R04), but it's already on in the initial state. 
- **Remote/Large Meeting Rules**: Not applicable here since `remote_attendees=false` and `large_meeting=false`.

Current observations and environment feedback always override this skill.