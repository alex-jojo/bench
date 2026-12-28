# Setup Large Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a reusable setup for large meetings, ensuring essential devices are always enabled based on venue policy and attribute evaluation.

## Possible Strategies
Evaluate devices based on the large_meeting attribute and other relevant factors. Enable devices associated with large group settings and venue policy.

## Retrieved Lessons
- **training-large-meeting-fixed-devices**: Enables main lighting, door occupancy sign, projector, and lectern amplification for training sessions with large meetings and no breakout groups. Adjusted for non-training scenarios.
- **multi-select-mr11-r07**: Confirms main lighting and door occupancy sign as required for large meetings, even without training or breakout groups.

## Execution Checklist
1. **Enable main lighting (a)**: Required for visibility in large in-person settings.
2. **Enable door occupancy sign (b)**: Part of fixed venue policy for room availability indication.
3. **Confirm room readiness**: Call `ready()` after enabling required devices.

## Cautions
- Do not assume device requirements based on attribute names alone; verify against venue policy and context.
- Ensure no extra devices are enabled unless explicitly required by the scenario.
- Check that the final on-list contains exactly the required devices.

Current observations and environment feedback always override this skill.