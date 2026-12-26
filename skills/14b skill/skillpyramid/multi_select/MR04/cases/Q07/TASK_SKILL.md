# Training Room Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for training sessions with specific attribute constraints (training=true, presentation=false, remote_attendees=false, large_meeting=false, breakout_groups=false)

## Possible Strategies
1. Evaluate each device against the five attributes using the fixed setup policy
2. Prioritize devices shown to be required in training scenarios (main lighting, lectern amplification, video conferencing terminal)
3. Avoid enabling devices not explicitly supported by reward signals or policy

## Retrieved Lessons
- From multi-select-mr04-r09: Lectern amplification (e) is required for training sessions, and main lighting (a) is always required
- From multi-select-mr04-r01: Video conferencing terminal (d) was enabled for training sessions even when remote_attendees was false
- From multi-select-mr04-r17: Training sessions may require video conferencing terminal (d) regardless of remote attendance

## Execution Checklist
1. Enable main lighting (a) as baseline requirement
2. Enable lectern amplification (e) for training sessions
3. Enable video conferencing terminal (d) for training sessions (based on R01 evidence)
4. Confirm room readiness with ready() when all required devices are enabled

## Cautions
- Do not assume device requirements based solely on device names
- The venue's fixed setup policy may have non-intuitive requirements
- Must strictly follow the policy that devices may be required based on up to two attributes
- Avoid enabling devices not supported by reward signals (e.g., door occupancy sign (b), background music (x))

Current observations and environment feedback always override this skill.