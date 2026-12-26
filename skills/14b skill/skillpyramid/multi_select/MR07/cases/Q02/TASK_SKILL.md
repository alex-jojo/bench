# Meeting Attribute Device Setup for Presentations

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a presentation meeting using the fixed setup policy, ensuring main lighting, projector, and lectern amplification are enabled.

## Possible Strategies
1. Enable main lighting as a foundational requirement
2. Evaluate presentation-specific device needs based on the fixed policy
3. Confirm room readiness with exact device set

## Retrieved Lessons
- **enable-main-lighting-on-room-ready**: Main lighting is foundational for room readiness and must be enabled first.
- **meeting-attribute-based-device-configuration**: For presentation meetings, enable projector (c) and lectern amplification (e) based on the fixed policy.

## Execution Checklist
1. Enable device "a" (Main lighting) using enable_device("a")
2. Enable device "c" (Projector) using enable_device("c") because presentation is true
3. Enable device "e" (Lectern amplification) using enable_device("e") because presentation is true
4. Confirm the on-list contains exactly ["a", "c", "e"] before calling ready()

## Cautions
- Do not assume device requirements based solely on attribute names; follow the fixed setup policy strictly.
- Avoid enabling devices like "f" (Shared whiteboard link) unless explicitly required by the fixed policy for this specific configuration.
- Ensure no extra devices are enabled, as this will cause task failure.

Current observations and environment feedback always override this skill.