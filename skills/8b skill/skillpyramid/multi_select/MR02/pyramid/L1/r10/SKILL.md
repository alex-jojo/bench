---
name: multi-select-mr02-r10
description: |
  Skill for enabling devices in breakout group scenarios with reused main lighting
---

# Device Enablement for Breakout Groups with Reused Main Lighting

## Purpose
Enables essential devices for breakout group sessions, reusing the main lighting capability from a shared skill.

## When to Use
- When `breakout_groups` is true
- When `remote_attendees` is false (all in-person)
- When `large_meeting` is false

## Inputs / Expected Context
- Meeting configuration parameters: `breakout_groups`, `remote_attendees`, `large_meeting`

## Workflow
1. [reuse skill: main-lighting-required | when: large_meeting=true or training=true or remote_attendees=true | provides: main lighting (a)]
2. Enable **shared whiteboard link (f)** when `breakout_groups` is true
3. Enable **door occupancy sign (b)** when `remote_attendees` is false
4. Exclude **lectern amplification (e)** and **background music (x)** as they yield 0 reward for enabling

## Verification
- Confirm device `a` (main lighting) is enabled via the shared skill
- Confirm device `f` (whiteboard link) is enabled for breakout groups
- Confirm device `b` (door sign) is enabled for in-person attendance

## Constraints / Guardrails
- Only applies to breakout group configurations
- Does not handle lighting requirements for large meetings or training sessions
- Must be combined with other skills for complete device setups

## Output
- Main lighting (a) enabled via shared skill
- Shared whiteboard link (f) enabled for breakout groups
- Door occupancy sign (b) enabled for in-person attendance
