# Setup Large Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a large in-person meeting with no remote attendees, presentations, training, or breakout groups.

## Possible Strategies
1. Enable main lighting (a) for visibility in large meetings
2. Enable door occupancy sign (b) to manage room access for large groups
3. Verify no other devices are required based on attribute values

## Retrieved Lessons
- **Main lighting (a)** is required for large meetings (confirmed by multiple trajectories)
- **Door occupancy sign (b)** is required for large meetings (supported by successful setups)
- **Projector (c)**, **video conferencing terminal (d)**, **shared whiteboard link (f)** are excluded due to false attributes
- **Decorative lights (y)** and **background music (x)** are not required for this configuration

## Execution Checklist
- Enable device 'a' (Main lighting) first to ensure visibility
- Enable device 'b' (Door occupancy sign) to signal room usage
- Call ready() after enabling both required devices

## Cautions
- Avoid enabling devices not explicitly required by the policy
- Do not assume device necessity based on name alone
- Verify final setup with ready() to ensure no extra devices are included

Current observations and environment feedback always override this skill.