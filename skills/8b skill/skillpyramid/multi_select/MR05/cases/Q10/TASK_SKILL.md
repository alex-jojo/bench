# Device Requirements for Training with Remote Attendees and Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure essential devices for training sessions involving remote attendees and breakout groups, ensuring compliance with the fixed setup policy.

## Possible Strategies
1. Enable **Main lighting (a)** and **Door occupancy sign (b)** for basic room visibility and status.  
2. Enable **Video conferencing terminal (d)** for remote attendees.  
3. Enable **Lectern amplification (e)** for training sessions.  
4. Enable **Shared whiteboard link (f)** for breakout groups.  
5. Confirm room readiness with `ready()`.

## Retrieved Lessons
- **device-requirements-training-remote-breakout**: Requires `a`, `b`, `d`, `e`, and `f` for training with remote breakout groups.  
- **device-requirements-large-meetings**: Confirms `d` and `f` are critical for large meetings with breakout groups.  
- **device-requirements-training-remote-presentation**: Excludes `c` (projector) and `x` (background music) due to zero rewards in historical records.

## Execution Checklist
- **Enable `a`**: Main lighting for room visibility.  
- **Enable `b`**: Door occupancy sign for attendance tracking.  
- **Enable `d`**: Video conferencing terminal for remote attendees.  
- **Enable `e`**: Lectern amplification for training sessions.  
- **Enable `f`**: Shared whiteboard link for breakout groups.  
- **Call `ready()`**: Final confirmation of device configuration.  

## Cautions
- Avoid enabling `c` (projector) or `x` (background music) unless explicitly required by policy.  
- Do not assume `a` and `b` are pre-enabled; enable them explicitly if the initial `on` list is empty.  
- Ensure all devices are enabled before calling `ready()` to avoid incomplete configurations.  

Current observations and environment feedback always override this skill.