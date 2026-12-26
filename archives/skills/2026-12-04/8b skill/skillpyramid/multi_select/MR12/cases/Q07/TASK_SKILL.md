# Configure Room for Training Session

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a training session by turning on required devices and turning off non-required ones based on booking attributes.

## Possible Strategies
1. Check if device 'a' is on (required for training)
2. Turn off devices 'e', 'f', and 'y' (non-required when training is true)
3. Ensure device 'c' remains on (already on in initial state)
4. Call ready() when all required devices are on and others are off

## Retrieved Lessons
- Training sessions require devices 'a' and 'c' to be on
- Non-required devices (e.g., 'e', 'f', 'y') should be off
- Verify each device state against the target configuration

## Execution Checklist
- Check if device 'a' is on. If not, turn it on.
- Verify device 'c' remains on (already on in initial state)
- Confirm devices 'e', 'f', and 'y' are off. If any are on, turn them off.
- Ensure no other devices are on (non-required devices should be off)
- Call ready() when all required devices are on and others are off

## Cautions
- This strategy assumes training sessions always require devices 'a' and 'c'
- Verify device states after each adjustment
- The initial observation shows devices 'c', 'e', 'f', 'y' are on - these need verification against the target configuration
- Reserve one call to finish with ready()

Current observations and environment feedback always override this skill.