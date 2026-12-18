# Device Requirements for Training Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a training session based on the fixed setup policy and attribute-based dependencies.

## Possible Strategies
1. Verify training session status (training = true)
2. Evaluate attribute-based device requirements:
   - Enable base devices (a, b) for all training sessions
   - Check if additional devices are required based on attributes
3. Enable devices sequentially according to policy
4. Confirm room readiness with final check

## Retrieved Lessons
- Base devices (a, b) are always required for training sessions
- Additional devices depend on specific attribute combinations
- Avoid assumptions about device requirements based on attribute names
- Fixed policy may override intuitive expectations

## Execution Checklist
1. Confirm training = true (already satisfied)
2. Enable **Main lighting (a)** for basic room visibility
3. Enable **Door occupancy sign (b)** to indicate room status
4. Verify no other attributes (presentation, remote_attendees, etc.) require additional devices
5. Call ready() to confirm room setup

## Cautions
- Training sessions may require devices beyond explicit attributes
- Avoid enabling devices not specified by the fixed policy
- Ensure all devices are enabled before calling ready()
- The policy may require devices not directly indicated by attribute names

Current observations and environment feedback always override this skill.