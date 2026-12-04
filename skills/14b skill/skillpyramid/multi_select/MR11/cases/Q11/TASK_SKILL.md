# Room Configuration for Breakout Training Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Ensure room devices are correctly configured for meetings involving breakout groups, large attendance, presentations, remote participants, and training sessions.

## Possible Strategies
1. Apply breakout group device configuration first (a, b, f on; d, x, y off).
2. Verify training and large meeting requirements (a, b on; f off if not already handled).
3. Confirm presentation requirements (if applicable) while respecting breakout group constraints.
4. Ensure all non-required devices are off.

## Retrieved Lessons
- **breakout-group-device-configuration**: When breakout_groups is true, ensure a, b, and f are on while d, x, and y are off.
- **multi-select-mr11-r08**: For training, large meetings, and remote attendees, ensure a and b are on, f is off, and d/e remain on unless overridden.
- **multi-select-mr11-r17**: For large remote presentations with breakout groups, prioritize breakout group configuration over additional device states.

## Execution Checklist
1. **Apply Breakout Group Configuration**:
   - Turn on devices **a**, **b**, and **f** if not already on.
   - Turn off devices **d**, **x**, and **y** if not already off.

2. **Verify Training and Large Meeting Requirements**:
   - Ensure **a** and **b** are on (already covered in step 1).
   - Ensure **f** is off (already covered in step 1 if breakout_groups is true).

3. **Check for Presentation Requirements**:
   - If **presentation** is true, ensure devices **c** and **e** are on (if not already on).
   - Note: Breakout group configuration may override **d**'s state, so avoid conflicts by prioritizing breakout rules.

4. **Ensure All Non-Required Devices Are Off**:
   - Confirm **x** and **y** are off (from initial observation).
   - Ensure no other devices (e.g., **c**, **e**) are left on unless required by specific attributes.

5. **Call ready()**:
   - Only after all required devices are on and others are off.

## Cautions
- Breakout group configuration (a, b, f on; d, x, y off) takes precedence over conflicting rules from other attributes.
- Device **f**'s state may conflict between breakout groups (on) and training (off) rules; prioritize breakout_groups if true.
- Device **d** is off in breakout groups but may be on for large meetings; ensure consistency with the latest policy.
- Do not assume device roles (e.g., **c**, **e**) without explicit rules from the current observation or policy.

Current observations and environment feedback always override this skill.