---
name: multi-select-mr02-r12
description: |
  Provisional Skill: Device Requirements for Large Meetings with Presentations and Breakout Groups
---

# Provisional Skill: Device Requirements for Large Meetings with Presentations and Breakout Groups

## Purpose
Provides device configuration for large meetings with presentations and breakout groups, leveraging reusable lighting requirements.

## When to Use
- When `large_meeting` is true
- When `presentation` is true
- When `breakout_groups` is true

## Inputs / Expected Context
- Meeting size (`large_meeting` boolean)
- Session type (`presentation` boolean)
- Group structure (`breakout_groups` boolean)

## Workflow
1. [reuse skill: main-lighting-required | when: large_meeting=true | provides: Main lighting activation for visibility]
2. Enable projector (c) for presentation display
3. Enable lectern amplification (e) for audio support
4. Enable door occupancy sign (b) to indicate room usage

## Verification
- Confirm device `a` (Main lighting) is enabled via the reused skill
- Validate projector (c), lectern (e), and door sign (b) are enabled in the on-list

## Constraints / Guardrails
- Requires main lighting to be enabled through the dedicated skill
- Door occupancy sign (b) is specific to large group scenarios
- Does not handle non-large meeting configurations

## Output
- Main lighting (a) enabled for visibility
- Projector (c), lectern (e), and door sign (b) activated for presentation and breakout group needs
