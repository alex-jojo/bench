# Room Setup for Large Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Environment configuration for large meetings with training sessions, ensuring correct device states based on booking attributes.

## Possible Strategies
Determine required device states based on the combination of `large_meeting: true` and `training: true`, adjusting devices accordingly and confirming readiness through the `ready()` function.

## Retrieved Lessons
- **multi-select-mr01-r07** suggests that for large meetings with training (but no breakout groups), devices `a` and `b` should be turned on, while `y` should be turned off. This aligns with the need to activate core presentation/training devices and disable non-essential ones.
- **multi-select-mr01-r19** indicates that under similar conditions (training and large meetings), devices `a`, `c`, and `e` should be on, while `f` and `y` should be off. This reinforces the pattern of activating central devices and deactivating others.
- **multi-select-mr01-r09** implies that when `large_meeting: true` and `training: true`, devices `a`, `b`, `c`, and `e` are required to be on, while `d` and `x` should be off. This supports the inclusion of additional core devices for training.

## Execution Checklist
1. **Check current device states**: Confirm which devices are already on (initial observation shows `c`, `e`, `f`, `y` are on).
2. **Adjust devices based on rules**:
   - Turn on devices `a` and `b` if not already on.
   - Ensure devices `c` and `e` remain on (they are already on).
   - Turn off devices `f` and `y` (they are currently on).
3. **Verify all required devices are on and others are off**:
   - Required: `a`, `b`, `c`, `e`
   - Non-required: `f`, `y`
4. **Call `ready()`** once all adjustments are confirmed.

## Cautions
- Device requirements are inferred from historical records and may not be explicitly defined in the setup policy. Always verify against current observations.
- If `breakout_groups` were true, additional devices (`a`, `b`) might be required, but this is not the case here.
- If `presentation` were true, additional devices (`d`, `x`) might be involved, but this is not the case here.
- A single example cannot confirm universal rules; future validation is recommended for consistency.

Current observations and environment feedback always override this skill.