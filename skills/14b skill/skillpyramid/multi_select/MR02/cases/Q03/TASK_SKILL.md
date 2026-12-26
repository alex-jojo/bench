# Meeting Room Device Setup for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with breakout groups and presentations using attribute-based device enablement rules.

## Possible Strategies
1. Evaluate attributes (presentation, breakout_groups) against device dependencies
2. Enable devices based on historical patterns from similar setups
3. Confirm configuration with ready() command

## Retrieved Lessons
- Training session setups (multi-select-mr02-r13) show main lighting (a) is always required for training, but this is not a training session
- Presentation attribute (true) requires projector (c) and lectern amplification (e) as seen in multi-select-mr02-r07
- Breakout groups (true) require shared whiteboard link (f) as shown in multi-select-mr02-r13

## Execution Checklist
1. Enable device c (Projector) for presentation attribute
2. Enable device e (Lectern amplification) for presentation attribute
3. Enable device f (Shared whiteboard link) for breakout_groups attribute
4. Confirm no other devices are needed (a, b, d, x, y not required based on current attributes)
5. Call ready() to confirm configuration

## Cautions
- Do not assume device requirements based on name similarity (e.g., main lighting not required here)
- Strictly follow attribute-based policy (only enable devices for attributes present in current request)
- Avoid enabling devices for attributes not present in the current booking profile

Current observations and environment feedback always override this skill.