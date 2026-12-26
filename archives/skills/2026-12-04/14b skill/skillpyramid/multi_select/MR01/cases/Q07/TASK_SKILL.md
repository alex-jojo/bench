# Meeting Room Setup Policy for Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Room configuration policy enforcement for training sessions based on historical data and device state tracking

## Possible Strategies
1. Identify required devices based on training attribute and historical patterns
2. Adjust devices from initial observation to target states
3. Confirm readiness when all required devices are on and others are off

## Retrieved Lessons
- From multi-select-mr01-r12: When training is true (even without presentation), devices a, b, c, e should be on while f and y should be off
- From multi-select-mr01-r20: Training sessions often require devices a, c, e to be on
- From multi-select-mr01-r07: Device state tracking shows f and y are often excluded in training scenarios

## Execution Checklist
1. Verify current booking attributes: training is true, other attributes are false
2. Check initial device states: c, e, f, y are on
3. Set devices a and b to on (if not already on)
4. Turn off devices f and y (if currently on)
5. Confirm no other devices are on (devices d, x, etc.)
6. Call ready() when all required devices are on and others are off

## Cautions
- Policy dependencies are not explicitly defined in historical records
- Device requirements for training sessions may vary based on unobserved attributes
- Single-episode evidence may not confirm always-on/always-off rules
- Device catalog completeness is assumed; unknown devices may exist

Current observations and environment feedback always override this skill.