# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room according to booking attributes when training is required, ensuring required devices are on and unnecessary ones are off.

## Possible Strategies
1. **Identify required devices** based on booking attributes (training, large_meeting, breakout_groups, etc.)
2. **Check current device states** against policy requirements
3. **Toggle devices** to match the target state
4. **Confirm readiness** with `ready()` once all devices are correctly configured

## Retrieved Lessons
- **Training (true)** requires devices **a** and **c** (from multi-select-mr12-r20)
- **Breakout_groups (false)** means device **f** is not required (from multi-select-mr12-r04)
- **Presentation (false)** and **remote_attendees (false)** mean devices **e** and **y** are not required (from multi-select-mr12-r03)
- **Large_meeting (false)** means device **d** is not required (from multi-select-mr12-r10)

## Execution Checklist
1. **Check device a**: Turn on if not already on (required for training)
2. **Check device b**: Turn on if not already on (inferred from training requirements)
3. **Check device c**: Already on (required for training)
4. **Check device e**: Turn off (not required)
5. **Check device f**: Turn off (not required)
6. **Check device y**: Turn off (not required)
7. **Call ready()** once all devices are correctly configured

## Cautions
- Avoid over-configuration by only turning on devices explicitly required by attributes
- Verify that device **b** is required based on training attributes (no explicit attribute links in current booking)
- Ensure final on-list matches policy requirements and booking attributes
- If all switches start correct, the room can succeed with zero process points

Current observations and environment feedback always override this skill.