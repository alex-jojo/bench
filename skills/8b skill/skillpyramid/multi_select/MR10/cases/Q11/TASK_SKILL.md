# Meeting Room Setup with Attribute-Based Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room by adjusting device states according to booking attributes: breakout groups, large meeting, presentation, remote attendees, and training. Ensures required devices are on and others are off.

## Possible Strategies
1. Apply device policies for training + breakout_groups (activate a/b, deactivate y)
2. Handle presentation + remote_attendees (activate a/b/c/d, deactivate x/f)
3. Address large_meeting requirements (activate d/e)
4. Verify all required devices are on and others are off

## Retrieved Lessons
- **Training + Breakout Groups**: Ensure devices 'a' and 'b' are on, 'y' is off (from `configure-training-breakout-groups` and `activate-a-b-deactivate-y`)
- **Presentation + Remote Attendees**: Activate 'a', 'b', 'c', 'd'; deactivate 'x', 'f' (from `multi-select-mr10-r16`)
- **Large Meeting**: Activate 'd' and 'e' (from `multi-select-mr10-r11`)

## Execution Checklist
1. **Verify Initial State**: 
   - Check current `on` list (initially contains x, y)
2. **Deactivate y** (required for training + breakout_groups):
   - Call `set_device("y", false)`
3. **Activate a and b** (required for training + breakout_groups):
   - Call `set_device("a", true)` if off
   - Call `set_device("b", true)` if off
4. **Deactivate x** (required for presentation + remote_attendees):
   - Call `set_device("x", false)`
5. **Activate c and d** (required for presentation + remote_attendees and large_meeting):
   - Call `set_device("c", true)` if off
   - Call `set_device("d", true)` if off
6. **Deactivate f** (required for presentation + remote_attendees):
   - Call `set_device("f", false)` if on
7. **Activate e** (required for large_meeting):
   - Call `set_device("e", true)` if off
8. **Confirm Final State**:
   - All required devices (a, b, c, d, e) must be on
   - All non-required devices (x, y, f) must be off
9. **Call ready()** when all conditions are met

## Cautions
- Assumes device catalog IDs match those in retrieved skills (a, b, c, d, e, f, x, y)
- If initial observation contains unexpected devices, adjust steps accordingly
- Prioritize attribute combinations with most specific rules first (training + breakout_groups)
- Reserve one call for `ready()` at the end

Current observations and environment feedback always override this skill.