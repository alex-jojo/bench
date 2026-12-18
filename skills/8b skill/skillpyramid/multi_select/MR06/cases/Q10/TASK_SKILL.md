# Device Setup for Training Meeting with Large Group, Remote Attendees, and Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a training session with large attendees, remote participants, and breakout groups.

## Possible Strategies
1. Enable **Video Conferencing Terminal (d)** for remote attendees
2. Activate **Main Lighting (a)** for visibility in large meetings
3. Use **Shared Whiteboard Link (f)** for breakout group collaboration
4. Activate **Door Occupancy Sign (b)** to manage large group access
5. Enable **Lectern Amplification (e)** for training session audio support

## Retrieved Lessons
- **Video Conferencing Terminal (d)** is required for remote attendees (confirmed by multiple trajectories)
- **Main Lighting (a)** is always required for large meetings
- **Shared Whiteboard Link (f)** is essential for breakout groups
- **Door Occupancy Sign (b)** is required for large meetings
- **Lectern Amplification (e)** supports training sessions

## Execution Checklist
1. enable_device("d") - Video Conferencing Terminal for remote attendees
2. enable_device("a") - Main Lighting for large meeting visibility
3. enable_device("f") - Shared Whiteboard Link for breakout groups
4. enable_device("b") - Door Occupancy Sign for large group management
5. enable_device("e") - Lectern Amplification for training audio
6. ready() - Confirm room setup completeness

## Cautions
- Avoid enabling **Projector (c)** without a presentation (presentation = false)
- Exclude **Background Music (x)** and **Decorative Lights (y)** unless explicitly required
- Verify all devices align with the policy's attribute-based requirements
- Do not assume device necessity based solely on attribute names

Current observations and environment feedback always override this skill.