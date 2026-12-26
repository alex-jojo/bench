# Breakout Group and Presentation Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices for scenarios with both breakout groups and presentations, ensuring required devices are on and others are off according to policy constraints.

## Possible Strategies
1. Activate breakout group devices (a and b) using the breakout-groups-activate-a-b skill
2. Verify presentation-specific devices (d and e) are on
3. Ensure no conflicting devices are active
4. Confirm setup with ready() command

## Retrieved Lessons
- breakout-groups-activate-a-b: Devices a and b should be on for breakout groups
- multi-select-mr10-r16: Presentation devices must be active with breakout group delegation
- multi-select-mr10-r01: Reuse activation logic for breakout groups and presentations

## Execution Checklist
1. Confirm breakout_groups is true (current booking attribute)
2. Ensure devices a and b are on (use breakout-groups-activate-a-b skill if needed)
3. Verify devices d and e are on (presentation requirement)
4. Check that no other devices are unexpectedly on
5. Call ready() when all required devices are on and others are off

## Cautions
- Device roles (presentation vs. breakout) must be explicitly mapped from the catalog
- Conflicting attribute requirements must be resolved per policy constraints
- Initial observation may already match target state, requiring no changes
- If any device is in incorrect state, set it first then verify with updated on-list

Current observations and environment feedback always override this skill.