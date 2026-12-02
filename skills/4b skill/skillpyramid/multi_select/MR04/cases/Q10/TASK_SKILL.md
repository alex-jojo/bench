# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes (breakout groups, presentation, remote attendees) and policy rules.

## Possible Strategies
1. Map booking attributes to device requirements using policy rules.
2. Verify initial device states against target configuration.
3. Call `ready()` if initial state matches target.

## Retrieved Lessons
- **Presentation (true)** requires devices `a` (projector) and `f` (screen).
- **Remote attendees (true)** requires device `b` (video conferencing).
- **Breakout groups (true)** requires devices `a`, `c`, `d` (group-specific devices).
- **Training (false)** and **large_meeting (false)** eliminate training-specific or large-scale equipment needs.

## Execution Checklist
- **Check initial state**: Devices `a`, `b`, `c`, `d`, `f` are already on.
- **Verify requirements**: 
  - `a` is required by presentation and breakout groups.
  - `b` is required by remote attendees.
  - `c` is required by breakout groups.
  - `d` is required by breakout groups.
  - `f` is required by presentation.
- **Confirm no unrequired devices are on**: Devices `x` and `y` are off, aligning with policy.
- **Call `ready()`**: Initial state matches target configuration.

## Cautions
- Assume device catalog IDs correspond to attributes.
- Verify initial states match target before calling `ready()`.
- Do not toggle devices unless explicitly required by attributes.
- If initial state differs from target, adjust devices one at a time and verify updates.

Current observations and environment feedback always override this skill.