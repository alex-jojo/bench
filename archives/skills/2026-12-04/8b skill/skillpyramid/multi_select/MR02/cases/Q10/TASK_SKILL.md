# Meeting Room Setup with Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room based on booking attributes (breakout groups, presentation, remote attendees) and device setup policies, ensuring required devices are on and others are off.

## Possible Strategies
1. **Identify Required Devices**: 
   - For `remote_attendees = true` and `breakout_groups = true`, ensure devices **d**, **e**, **f** are **on** (from R05).
   - For `presentation = true`, keep device **a** **on** (from R11).
   - For `breakout_groups = true`, ensure device **f** remains **on** (from R04).
2. **Adjust Current State**:
   - Turn **e** **on** if it's off (initial state shows it's off).
   - Turn **c** **off** if it's on (from R05 and R18).
   - Leave **a**, **b**, **d**, **f** **on** as they align with policies.
3. **Final Check**:
   - Confirm all required devices are **on** and others are **off** before calling `ready()`.

## Retrieved Lessons
- **R05**: When `remote_attendees` and `breakout_groups` are true, **d**, **e**, **f** must be on. Device **c** is off.
- **R18**: For `remote_attendees` and `large_meeting` true, **a** and **b** are on. However, **c** is off.
- **R04**: For `breakout_groups` true, **f** must remain on. **e** is on if training is true.
- **R11**: `presentation` true requires **a** to stay on. Turning off **f** or **y** causes failure.

## Execution Checklist
- **Check device e**: If off, call `set_device("e", true)`.
- **Check device c**: If on, call `set_device("c", false)`.
- **Verify final state**: Ensure **a**, **b**, **d**, **e**, **f** are on; **c** is off.
- **Call ready()**: Only after all adjustments are confirmed.

## Cautions
- Assumes device catalog mappings align with policy rules (e.g., **e** is tied to `presentation`/`training`).
- No commands available for execution in this framework; adapt to current action space.
- Policy may require additional devices (e.g., **y**) not addressed in retrieved skills.
Current observations and environment feedback always override this skill.