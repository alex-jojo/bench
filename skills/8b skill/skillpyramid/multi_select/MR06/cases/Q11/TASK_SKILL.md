# Meeting Room Setup with Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (training, breakout_groups, large_meeting, remote_attendees, presentation) and initial device states to ensure proper setup for meetings.

## Possible Strategies
1. **Prioritize required devices** based on attribute combinations:
   - Training (training = true) requires devices **a** and **c** to be on.
   - Breakout groups (breakout_groups = true) requires devices **b**, **e**, and **f** to be on.
   - Large meetings (large_meeting = true) requires devices **e** and **f** to remain on.
   - Remote attendees (remote_attendees = true) requires device **y** to be off.
   - For large meetings and remote attendees, device **d** must be on.

2. **Check initial states** against target configuration:
   - If a device is already in the correct state, leave it.
   - If a device is incorrect, use `set_device(device, on)` to adjust it.

3. **Final confirmation**:
   - Call `ready()` only when all required devices are on and others are off.

## Retrieved Lessons
- **Training and breakout groups** require **a**, **b**, **c**, **e**, **f** to be on.
- **Large meetings** and **remote attendees** require **d** to be on and **y** to be off.
- **Presentation** and **training** may influence device states, but no explicit rules are provided for them in this context.

## Execution Checklist
1. **Check device y**:  
   - If **y** is on (initial state), turn it off using `set_device("y", false)`.

2. **Ensure devices a, c, b, e, f are on**:  
   - If any of these devices are off, call `set_device(device, true)` for each required device.

3. **Check device d**:  
   - If **d** is off, call `set_device("d", true)` due to large_meeting and remote_attendees being true.

4. **Check device x**:  
   - If **x** is on (initial state), turn it off using `set_device("x", false)` based on evidence from historical records.

5. **Final confirmation**:  
   - Call `ready()` only after all required devices are on and others are off.

## Cautions
- **Avoid conflicts**: If multiple rules apply to a device, prioritize explicit requirements (e.g., large_meeting overrides breakout_groups for device **e**).
- **No device left in incorrect state**: Ensure all devices match the final on-list after applying all rules.
- **Reserve one call for `ready()`**: Do not call `ready()` prematurely unless all devices are correctly configured.

Current observations and environment feedback always override this skill.