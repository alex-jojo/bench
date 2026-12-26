# Meeting Room Training Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions by applying rules from the policy, ensuring required devices are on and others are off based on booking attributes.

## Possible Strategies
1. **Activate training-specific devices**: Turn on device `a` (required for training).
2. **Deactivate non-essential devices**: Turn off devices `e`, `f`, and `y` which are not required for training.
3. **Verify final state**: Confirm all required devices are on and others are off before calling `ready()`.

## Retrieved Lessons
- **Training Requirement**: Device `c` is already on (initial state), and device `a` must be explicitly turned on for training sessions.
- **Non-Essential Devices**: Devices `e`, `f`, and `y` are initially on but must be turned off for training sessions, as evidenced by historical trajectories (e.g., `multi-select-mr06-r12`).
- **Policy Consistency**: Ensure no device is left in an incorrect state based on attribute combinations, prioritizing explicit training requirements.

## Execution Checklist
- **Check Initial State**: Confirm devices `c`, `e`, `f`, `y` are on.
- **Set Device `a` to On**: Use `set_device("a", true)` if it is off.
- **Set Devices `e`, `f`, `y` to Off**: Use `set_device("e", false)`, `set_device("f", false)`, and `set_device("y", false)` to match training requirements.
- **Call `ready()`**: Only after all required devices are on and others are off.

## Cautions
- **Unresolved Conflicts**: Device `d`’s state is not explicitly addressed in training-specific rules; ensure it remains off unless required by other attributes.
- **Attribute Prioritization**: Training requirements take precedence over other attributes (e.g., `large_meeting` or `remote_attendees`).
- **State Verification**: Double-check device states after each `set_device` call to avoid redundant actions or errors.

Current observations and environment feedback always override this skill.