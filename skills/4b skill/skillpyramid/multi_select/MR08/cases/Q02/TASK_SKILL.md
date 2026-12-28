# Meeting Room Device Selection for Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device setup for meetings with presentation needs, based on attribute-driven requirements.

## Possible Strategies
Map presentation attribute to required devices (projector, whiteboard, amplification), and confirm setup.

## Retrieved Lessons
- attribute-to-device-mapping: Presentation true enables projector (c) and lectern amplification (e).
- device-selection-based-on-meeting-attributes: Only devices directly tied to attributes are enabled.

## Execution Checklist
1. **Enable projector (c)**: Required for presentation.
2. **Enable lectern amplification (e)**: Required for presentation.
3. **Confirm setup**: Call `ready()` after enabling exactly these devices.

## Cautions
- Do not assume devices are required based on names alone; follow attribute-based policy.
- Exclude untested devices like door occupancy sign (b), background music (x), and decorative lights (y) unless explicitly justified.
- Ensure the final on-list contains only devices directly required by the attributes.

Current observations and environment feedback always override this skill.