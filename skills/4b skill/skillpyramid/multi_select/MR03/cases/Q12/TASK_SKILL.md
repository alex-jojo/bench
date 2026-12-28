# Setup Meeting Room for Training

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Setup for Training with Large Group and Breakout Sessions

## Possible Strategies
Identify devices based on attributes: training requires projector and whiteboard, large meeting needs lighting and music, breakout groups may require video conferencing terminal, and presentation needs amplification.

## Retrieved Lessons
- **Training (true)** → Requires **Projector (c)** and **Lectern amplification (e)** for presentations.
- **Large meeting (true)** → Implies **Main lighting (a)** and **Door occupancy sign (b)** are enabled per fixed policy.
- **Breakout groups (true)** → Requires **Shared whiteboard link (f)** for collaboration.
- **Presentation (true)** → Confirms **Projector (c)** is needed.
- **Remote attendees (false)** → No video conferencing terminal (d) required.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for large meetings per fixed policy.
2. **Enable Door occupancy sign (b)**: Required for large meetings per fixed policy.
3. **Enable Projector (c)**: Required for training and presentation.
4. **Enable Lectern amplification (e)**: Required for training sessions.
5. **Enable Shared whiteboard link (f)**: Required for breakout group collaboration.
6. **Call ready()**: Confirm the on-list contains exactly the required devices.

## Cautions
- Ensure no unnecessary devices are enabled (e.g., Video conferencing terminal (d) is not required here).
- Verify device requirements align with the fixed setup policy.
- Current observations and environment feedback always override this skill.