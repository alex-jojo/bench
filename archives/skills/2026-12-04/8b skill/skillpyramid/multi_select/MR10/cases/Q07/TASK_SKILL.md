# Setup Training Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a training session by adjusting devices according to the venue's fixed setup policy, ensuring required devices are on and others are off.

## Possible Strategies
1. **Identify Required Devices**: For training sessions, ensure devices `a` and `b` are on, and device `y` is off (based on `activate-a-b-deactivate-y` logic). 
2. **Check Initial States**: Compare current device states with target states. 
3. **Adjust Devices**: Turn on/off devices as needed to match the target configuration. 
4. **Confirm Readiness**: Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **activate-a-b-deactivate-y**: Training sessions require devices `a` and `b` to be on, and device `y` to be off. This applies even if `breakout_groups` is false, as the policy prioritizes training-specific configurations. 
- **configure-training-breakout-groups**: Reuses the logic from `activate-a-b-deactivate-y` for training sessions, ensuring consistency in device states. 

## Execution Checklist
- **Check `y` State**: Device `y` is currently on. Turn it off if it should be off for training. 
- **Check `a` and `b` States**: Devices `a` and `b` are off. Turn them on if required for training. 
- **Verify Other Devices**: Ensure devices not required for training (e.g., `c`, `e`, `f`) are off. 
- **Call `ready()`**: Only after all required devices are on and others are off.

## Cautions
- **Assume Policy Consistency**: The skill assumes the venue's setup policy aligns with the logic from `activate-a-b-deactivate-y`. Adjust if policy differs. 
- **No Rule for `c`, `e`, `f`**: These devices are not explicitly governed by the retrieved skills. Turn them off unless required by other attributes. 
- **Prioritize Training Rules**: Even if `breakout_groups` is false, training-specific rules (e.g., `y` off) take precedence. 

Current observations and environment feedback always override this skill.