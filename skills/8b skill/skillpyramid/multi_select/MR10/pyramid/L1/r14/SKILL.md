---
name: device-enablement-for-presentations-breakout
description: |
  Enables essential devices for meetings with presentation and breakout groups
---

# Device Enablement for Presentations and Breakout Groups

## Purpose
Enables required devices for meetings featuring presentations and breakout groups, building on foundational room setup.

## When to Use
- When `presentation = true` and `breakout_groups = true`
- After completing [reuse skill: main-lighting-and-door-sign]

## Inputs / Expected Context
- `presentation` flag indicating if a presentation is planned
- `breakout_groups` flag indicating if attendees will split into groups

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: room preparation | provides: basic lighting and occupancy indication]
2. If `presentation = true`, enable Projector (c)
3. If `breakout_groups = true`, enable Shared Whiteboard Link (f)
4. Confirm readiness with final check

## Verification
- [reuse skill: main-lighting-and-door-sign] is properly invoked in the on-list
- Projector (c) is enabled when `presentation = true`
- Shared Whiteboard Link (f) is enabled when `breakout_groups = true`
- No unnecessary devices are enabled

## Constraints / Guardrails
- [reuse skill: main-lighting-and-door-sign] must be enabled first
- Projector (c) is required for presentations
- Shared Whiteboard Link (f) is required for breakout groups
- No direct manipulation of devices `a` or `b` after foundational setup
- Must follow reuse reference pattern for shared capabilities
