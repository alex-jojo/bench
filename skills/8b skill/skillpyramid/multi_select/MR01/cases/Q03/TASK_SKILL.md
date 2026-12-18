# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Configuration for meetings with breakout groups and presentations

## Possible Strategies
1. Enable projector (c) for presentation needs
2. Enable shared whiteboard link (f) for breakout group collaboration
3. Verify against historical patterns where breakout groups required f and presentations required c

## Retrieved Lessons
- From device-requirements-training-presentations-breakout-groups: Breakout groups don't require shared whiteboard link (f) in training contexts, but presentation requires projector (c)
- From multi-select-mr01-r06: Breakout groups require shared whiteboard link (f) when planning breakout groups
- From multi-select-mr01-r18: Foundational lighting (a) and door occupancy sign (b) are required for training with breakout groups, but training is false here

## Execution Checklist
1. Enable device 'c' (Projector) for presentation
2. Enable device 'f' (Shared whiteboard link) for breakout groups
3. Call ready() to confirm configuration

## Cautions
- Avoid assuming device necessity from attribute names; verify against policy and historical data
- The absence of training means skills related to training sessions may not apply
- Ensure no extra devices are enabled beyond those required by the attributes

Current observations and environment feedback always override this skill.