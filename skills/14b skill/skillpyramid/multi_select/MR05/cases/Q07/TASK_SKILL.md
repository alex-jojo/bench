# Training Room Setup Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for training sessions based on venue policy, attribute combinations, and historical success patterns

## Possible Strategies
Evaluate training-specific rules with attribute dependencies, using retrieved skills as guidance for device dependencies and conditional logic

## Retrieved Lessons
- multi-select-mr05-r17: Lighting reuse patterns for training sessions show that core lighting/occupancy setup (a, b) is only required when large_meeting=true
- multi-select-mr05-r19: Lectern amplification (e) is always required when training=true, regardless of other attributes
- multi-select-mr05-r11: Shared lighting/sign logic indicates a and b are only required when large_meeting=true

## Execution Checklist
1. Confirm training=true from initial observation
2. Check if any of presentation, remote_attendees, breakout_groups, or large_meeting are true
   - In this case, all are false except training
3. Enable device e (Lectern amplification) as it is required for training sessions
4. Do not enable a, b, c, d, f, x, or y as their required conditions are not met
5. Call ready() after enabling required device

## Cautions
- Do not assume device requirements based solely on device names
- Verify attribute combinations against policy rules
- Historical records show devices left off in failed episodes have no labels
- Only enable devices when their specific required conditions are explicitly met

Current observations and environment feedback always override this skill.