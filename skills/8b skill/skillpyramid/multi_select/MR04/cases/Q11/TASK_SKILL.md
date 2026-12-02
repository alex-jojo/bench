# Room Setup for Multipurpose Meeting Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room with multiple attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) by applying attribute-based device logic from retrieved skills.

## Possible Strategies
1. Apply attribute-based rules from room-setup-training-breakout-groups for training+breakout_groups
2. Apply rules from room-setup-large-meeting-remote for large_meeting+remote_attendees
3. Combine device requirements from both strategies
4. Adjust devices one at a time using set_device
5. Confirm completion with ready()

## Retrieved Lessons
- For training+breakout_groups: Always keep devices a and d on (initially on and not modified)
- For large_meeting+remote_attendees: Activate devices a, b, and e; leave c and e as-is
- When multiple attributes apply, prioritize the most specific attribute combinations
- Device y should remain off as it didn't earn a reward in observed trajectories

## Execution Checklist
1. Check current device states from observation: ["x", "y"]
2. Apply training+breakout_groups rules:
   - Ensure devices a and d are on (already on in initial state)
3. Apply large_meeting+remote_attendees rules:
   - Activate devices a, b, e (if not already on)
   - Leave devices c and e as-is
4. Verify presentation requirements (no explicit rules, so assume no changes)
5. Confirm all required devices are on and others are off
6. Call ready() when all adjustments are complete

## Cautions
- This skill assumes attribute-based policy consistency
- Device y should remain off as it didn't earn a reward in observed trajectories
- If device interactions are non-linear, manual adjustment may be needed
- Current observations and environment feedback always override this skill