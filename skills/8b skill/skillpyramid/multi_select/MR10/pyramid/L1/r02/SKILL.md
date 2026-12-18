---
name: multi-select-mr10-r02
description: |
  Provisional Skill: Device Requirements for Training Sessions with Remote Attendees and Breakout Groups
---

# Device Requirements for Training Sessions with Remote Attendees and Breakout Groups

## Purpose
Determines required devices for training sessions with remote attendees and breakout groups, building on foundational room setup.

## When to Use
- When organizing training sessions with remote participants and breakout groups
- After confirming foundational room setup with [reuse skill: main-lighting-and-door-sign | when: preparing a room for training sessions with remote attendees and breakout groups | provides: essential room setup]

## Inputs / Expected Context
- `training` attribute set to true
- `remote_attendees` attribute set to true
- `breakout_groups` attribute set to true

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: preparing a room for training sessions with remote attendees and breakout groups | provides: essential room setup]
2. Enable Shared whiteboard link (f) for collaborative training needs
3. Enable Video conferencing terminal (d) to support remote attendees
4. Confirm readiness with final check

## Verification
- Shared whiteboard link (f) and Video conferencing terminal (d) are enabled in the on-list
- Main lighting (a) and Door occupancy sign (b) are confirmed via the reused skill
- No conflicting devices are enabled
- Required devices match the training session configuration

## Constraints / Guardrails
- Must be used in conjunction with foundational room setup
- Cannot override device requirements from the reused skill
- Only applicable when all specified attributes (training, remote_attendees, breakout_groups) are true
- Does not handle device requirements for non-training sessions or single-group meetings

## Output
Confirmed device configuration for training sessions with remote attendees and breakout groups
