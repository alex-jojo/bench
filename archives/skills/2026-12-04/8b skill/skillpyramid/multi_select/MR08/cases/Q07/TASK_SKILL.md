# Configure Training Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a training session by applying attribute-driven policies, ensuring required devices are on and others are off.

## Possible Strategies
1. **Identify Required Devices**: For training sessions, ensure devices `a`, `c`, and `e` are on (based on `multi-select-mr08-r20`). 
2. **Adjust Non-Required Devices**: Turn off devices not required by the policy (e.g., `f`, `y`) if they are initially on. 
3. **Verify States**: Confirm all required devices are on and others are off before calling `ready()`.

## Retrieved Lessons
- **Training Requirements**: When `training` is true, devices `a`, `c`, and `e` must be on (from `multi-select-mr08-r20`). 
- **Non-Required Devices**: Devices not explicitly required by the policy (e.g., `f`, `y`) must be turned off, even if initially on. 
- **Policy Enforcement**: Always align device states with the fixed setup rules derived from attribute combinations (from `device-configuration-attribute-combination`).

## Execution Checklist
1. **Check Initial State**: Confirm devices `c`, `e`, `f`, and `y` are on (as per initial observation). 
2. **Turn On `a`**: Use `set_device("a", true)` if it is off. 
3. **Turn Off `f`**: Use `set_device("f", false)` if it is on. 
4. **Turn Off `y`**: Use `set_device("y", false)` if it is on. 
5. **Call `ready()`**: After all required devices are on and others are off. 

## Cautions
- **Initial State Overrides**: Even if a device is initially on, it must be turned off if not required. 
- **Attribute Conflicts**: Ensure no conflicting rules (e.g., `remote_attendees`) override the training-specific policy. 
- **Policy Consistency**: Verify the fixed setup rules apply uniformly across episodes. 

Current observations and environment feedback always override this skill.