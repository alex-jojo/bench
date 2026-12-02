# Meeting Room Setup for Training and Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a training session with a large meeting by turning on required devices and turning off others based on the policy.

## Possible Strategies
1. Turn on devices `a` and `b` (required for training and large meetings).
2. Turn off devices `f` and `y` (not needed for this configuration).
3. Leave devices `c` and `e` as they are (already on and correct per policy).

## Retrieved Lessons
- **multi-select-mr05-r04**: For `training = true` and `large_meeting = true`, `a` and `b` must be on; `f` and `y` must be off. `e` remains as initial state.
- **multi-select-mr05-r11**: Activate `c` (already on) and deactivate `f`/`y` (initially on).
- **multi-select-mr05-r03**: Confirm `e` stays on as it aligns with initial state and training requirements.

## Execution Checklist
- **Check device `a`**: If off, turn it on.
- **Check device `b`**: If off, turn it on.
- **Check device `f`**: If on, turn it off.
- **Check device `y`**: If on, turn it off.
- **Verify final state**: Ensure `a`, `b`, `c`, and `e` are on; `f` and `y` are off.
- **Call ready()**: When all required devices are on and others are off.

## Cautions
- Assumes `a` and `b` are initially off; if already on, no action is needed.
- Confirms `e` remains on as per initial state and training rules.
- No action required for `c` since it is already on.
- If `f` or `y` are already off, skip their adjustment.
Current observations and environment feedback always override this skill.