# Meeting Room Remote Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with remote attendees, ensuring required devices are on and others are off according to the venue's setup policy.

## Possible Strategies
Determine required devices based on remote_attendees flag and adjust other devices accordingly, using historical patterns from similar setups.

## Retrieved Lessons
- multi-select-mr08-r07: When `remote_attendees: true` and `large_meeting: false`, devices **a**, **b**, **d**, and **e** must be on; device **y** must be off. Device **f** should be off if `breakout_groups: false`.
- multi-select-mr08-r13: When `training: true` and `breakout_groups: true`, devices **a**, **b**, **c**, **d**, **e** must be on; device **y** must be off.
- multi-select-mr08-r03: For remote training with large meetings and breakout groups, devices **a**, **b**, **d** must be on; **e**, **y** must be off.

## Execution Checklist
1. Verify current booking attributes: `remote_attendees: true`, `presentation: false`, `training: false`, `large_meeting: false`, `breakout_groups: false`.
2. Ensure devices **a**, **b**, **d**, and **e** are on.
3. Ensure devices **x**, **y**, and **f** are off.
4. Confirm no other devices are on (e.g., **c** if not required).
5. Call `ready()` when all required devices are on and others are off.

## Cautions
- Device mappings may vary by room; initial state may already match target.
- Must verify all devices against current booking attributes.
- If `breakout_groups: true`, device **f** should be on regardless of other attributes.
- Device **x** is not explicitly mentioned in any rule but should be off if not required by current attributes.

Current observations and environment feedback always override this skill.