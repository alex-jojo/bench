# Attribute-Driven Training Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions by ensuring required devices are on and non-essential devices are off, following venue policy rules.

## Possible Strategies
1. Activate devices required for training sessions (a, b)
2. Deactivate non-essential devices (f, y) that are initially on
3. Verify device states match policy requirements for training sessions

## Retrieved Lessons
- **attribute-driven-device-configuration**: Training requires devices a and b to be on
- **multi-select-mr01-r12**: Explicitly ensure devices a and c are on for training
- **multi-select-mr01-r20**: Devices f and y must be off during training sessions

## Execution Checklist
- Check if device a is on. If not, call `set_device("a", true)`
- Check if device b is on. If not, call `set_device("b", true)`
- Check if device f is on. If yes, call `set_device("f", false)`
- Check if device y is on. If yes, call `set_device("y", false)`
- Call `ready()` when all required devices are on and others are off

## Cautions
- Initial device states may already match target configuration
- Training-specific rules override other attribute combinations
- Verify all devices even if some are already correct
- Do not activate devices not required for training sessions
- Reserve one call to finish with `ready()`