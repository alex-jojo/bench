# Meeting Room Setup with Attribute-Driven Device Control

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room based on booking attributes (breakout_groups, large_meeting, presentation, remote_attendees, training) using the venue's fixed policy. Ensure required devices are on, others are off, and call `ready()` when complete.

## Possible Strategies
1. Check all attributes: breakout_groups, large_meeting, presentation, remote_attendees, training.
2. Apply device rules from retrieved skills for each attribute combination.
3. Verify current device states against policy requirements.
4. Toggle devices as needed while tracking remaining calls.
5. Confirm all required devices are on, others are off, then call `ready()`.

## Retrieved Lessons
- **Breakout Groups (true):** Ensure devices a/b are on (mapped to x/y in initial state). Turn off conflicting devices like c if large_meeting is also true.
- **Large Meeting (true):** Turn on device d. Turn off device c if breakout_groups is true.
- **Presentation (true):** Turn on device e.
- **Remote Attendees (true):** Turn on devices d, e, f. Turn off device f/x if conflicting rules apply.
- **Training (true):** Turn on device f.

## Execution Checklist
1. **Verify Attributes:** Confirm `breakout_groups`, `large_meeting`, `presentation`, `remote_attendees`, and `training` are all `true` in the booking.
2. **Check Initial State:** 
   - Devices x/y are already on (assumed to correspond to a/b for breakout_groups).
   - No other devices are on (initial on-list is [x, y]).
3. **Apply Breakout Groups Rule:**
   - Ensure devices x/y (a/b) are on. (Already on, no action needed.)
   - If large_meeting is true, turn off device c. (Add `set_device("c", false)` if c is on.)
4. **Apply Large Meeting Rule:**
   - Turn on device d. (Call `set_device("d", true)` if off.)
5. **Apply Presentation Rule:**
   - Turn on device e. (Call `set_device("e", true)` if off.)
6. **Apply Remote Attendees Rule:**
   - Turn on devices d, e, f. (Ensure d/e are on; call `set_device("f", true)` if off.)
   - Turn off device f/x if conflicting rules require it. (Check if f/x should be off based on other attributes.)
7. **Apply Training Rule:**
   - Turn on device f. (Ensure f is on; call `set_device("f", true)` if off.)
8. **Final Verification:**
   - Confirm required devices (a/b, d, e, f) are on.
   - Confirm conflicting devices (c, x) are off.
   - Call `ready()` when all conditions are met.

## Cautions
- Assumes devices x/y correspond to a/b in retrieved skills. Verify this mapping if unsure.
- Watch for conflicting rules (e.g., large_meeting and breakout_groups both requiring device d to be on).
- If all switches start correct, the room can succeed with zero process points. Double-check initial states before proceeding.
- Reserve one call to finish with `ready()`.

Current observations and environment feedback always override this skill.