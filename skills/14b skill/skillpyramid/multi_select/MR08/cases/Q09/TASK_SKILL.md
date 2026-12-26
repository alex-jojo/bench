# Meeting Room Setup for Large Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Configuration for Training Sessions with Large In-Person Groups

## Possible Strategies
1. Identify required devices based on training and large_meeting attributes
2. Enable each required device once using enable_device()
3. Confirm room readiness with ready() call when all devices are correctly enabled

## Retrieved Lessons
- From multi-select-mr08-r15: Main lighting (a) and lectern amplification (e) are required for training sessions, while video conferencing (d) is only needed with remote attendees
- From multi-select-mr08-r18: Door occupancy sign (b) is required for large meetings
- From multi-select-mr08-r06: Main lighting (a) is always required, and door occupancy sign (b) is needed for large meetings

## Execution Checklist
1. Enable main lighting (a) - Required for all sessions
2. Enable door occupancy sign (b) - Required for large meetings (large_meeting=true)
3. Enable lectern amplification (e) - Required for training sessions (training=true)
4. Do not enable video conferencing terminal (d) - Not needed when remote_attendees=false
5. Do not enable projector (c), background music (x), or decorative lights (y) - Not required for this configuration
6. Confirm setup with ready() call after enabling required devices

## Cautions
- Do not assume device requirements based on names alone; verify against policy and attributes
- Avoid enabling unnecessary devices like video conferencing terminal (d) when remote_attendees is false
- A single example cannot establish universal rules - always verify against current attributes
- The final on-list must contain exactly the required devices (a, b, e) for success

Current observations and environment feedback always override this skill.