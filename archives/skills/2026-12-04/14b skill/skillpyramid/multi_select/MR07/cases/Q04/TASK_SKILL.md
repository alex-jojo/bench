# Attribute-Based Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (breakout_groups, presentation, remote_attendees) to meet the venue's setup policy, ensuring required devices are on and others off.

## Possible Strategies
1. Identify active booking attributes: breakout_groups (true), presentation (true), remote_attendees (true).
2. Apply attribute-device mappings from retrieved rules, prioritizing combinations of up to two attributes.
3. Execute device state changes sequentially (one switch at a time).
4. Verify all required devices are on and others off before calling ready().

## Retrieved Lessons
- **attribute-based-device-configuration**: Core logic for mapping attributes to device states (e.g., breakout_groups + remote_attendees → d, e, f on; c off).
- **multi-select-mr07-r05**: Confirms d, e, f must be on when breakout_groups and remote_attendees are true; c must be off.
- **multi-select-mr07-r13**: Suggests a and b may be required for presentations (a on) and training/breakout groups (b on).

## Execution Checklist
1. **Check current on-list**: Devices a, b, d, e are on; f and c are off.
2. **Apply rule for breakout_groups + remote_attendees**:
   - Turn on device **f** (currently off).
   - Turn off device **c** (currently off; no action needed if already off).
3. **Verify other attributes**:
   - Presentation (true): Device **a** is already on (no action needed).
   - No rule explicitly requires **b** under current attributes, but it remains on per prior observations (assume baseline requirement).
4. **Ensure no other devices are on**: Devices **x, y** (not in initial on-list) are off by default.
5. **Call ready()** when all required devices (a, b, d, e, f) are on and others (c, x, y) are off.

## Cautions
- Device mappings depend on venue-specific policies not explicitly defined here.
- Avoid assuming device functions beyond given attributes (e.g., a and b may be baseline essentials).
- Strictly follow the "at most two attributes per device" policy.
- If c is initially on, turning it off earns a reward; if off already, no action is needed.
- Only one device should be adjusted at a time to avoid conflicts.

Current observations and environment feedback always override this skill.