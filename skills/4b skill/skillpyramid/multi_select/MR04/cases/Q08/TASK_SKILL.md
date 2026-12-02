# Room Setup for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a large meeting based on booking attributes and venue policy. Ensure required devices are on, unrequired devices are off, and confirm room readiness.

## Possible Strategies
1. Identify required devices based on booking attributes (large_meeting: true, breakout_groups: false)
2. Apply venue policy to determine device states (on/off)
3. Adjust device states to match target configuration
4. Verify final state aligns with attribute requirements and policy constraints

## Retrieved Lessons
- **Large meeting**: Devices `a`, `b`, `d` are required (based on multi-select-mr04-r12)
- **Unrequired devices**: `c`, `e`, `f`, `y` should be off (based on policy and booking attributes)
- **Policy priority**: Venue rules override initial device states

## Execution Checklist
- [ ] Confirm `large_meeting` is true and `breakout_groups` is false
- [ ] Ensure `a`, `b`, `d` are on (required for large meeting)
- [ ] Ensure `c`, `e`, `f`, `y` are off (not required for large meeting)
- [ ] Call `ready()` once all devices are correctly configured

## Cautions
- Initial device states may already match target; avoid redundant toggles
- Verify device states match the final on-list from successful episodes
- If `ready()` is called prematurely, the task may fail
- Policy rules take precedence over initial device states

Current observations and environment feedback always override this skill.