---
name: multi-select-mr10-r19
description: |
  Manages device setup for large meetings with breakout groups, reusing universal room readiness components
---

# Multi-Select MR10 R19

## Purpose
Configures room devices for large meetings with breakout groups, leveraging shared setup components.

## When to Use
- When organizing large meetings (large_meeting = true)
- When splitting attendees into breakout groups (breakout_groups = true)
- Regardless of remote attendance (remote_attendees = true or false)
- For both training and regular meetings

## Inputs / Expected Context
- Booking request specifying large_meeting = true and breakout_groups = true
- No specific device constraints beyond standard room readiness

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: room readiness | provides: basic lighting and occupancy indication]
2. Enable Shared whiteboard link (f) for breakout group collaboration
3. Confirm final setup with readiness check

## Verification
- Main lighting (a) and door occupancy sign (b) are enabled via shared skill
- Shared whiteboard link (f) is enabled for breakout groups
- No extraneous devices in final configuration

## Constraints / Guardrails
- Always requires shared room readiness components (a, b)
- Must enable Shared whiteboard link (f) for breakout functionality
- Excludes Projector (c) when presentation = false
- Cannot be used for non-large meetings or without breakout groups

## Output
Confirmed setup with essential lighting, occupancy indication, and breakout collaboration tools
