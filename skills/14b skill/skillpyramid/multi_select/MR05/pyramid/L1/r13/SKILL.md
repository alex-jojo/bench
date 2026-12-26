---
name: multi-select-mr05-r13
description: |
  Device Requirements for Large Meetings with Remote Breakout Groups
---

# Device Requirements for Large Meetings with Remote Breakout Groups

## Purpose
Determine required devices for large meetings with remote attendees and breakout groups, delegating core lighting/occupancy to a shared skill.

## When to Use
Triggered when:  
- `large_meeting = true`  
- `remote_attendees = true`  
- `breakout_groups = true`  
- `presentation = false`  
- `training = false`

## Inputs / Expected Context
- Initial request with above conditions  
- Catalog of devices (a, b, c, d, e, f, x, y)  
- Observation of `large_meeting = true`

## Workflow
1. [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: `large_meeting = true` | provides: Core lighting/occupancy setup]
2. Enable device `d` (Video conferencing terminal) for remote attendees (rewarded in step 3)
3. Enable device `f` (Shared whiteboard link) for breakout groups (rewarded in step 4)
4. Confirm final on-list contains a, b, d, f (devices c, y, e, x are excluded per evidence)

## Verification
- Devices `a` and `b` must be enabled via reuse reference  
- Devices `d` and `f` must be explicitly enabled and rewarded  
- Final on-list must contain exactly [a, b, d, f]  
- No reward for enabling c, y, e, x

## Constraints / Guardrails
- Only applies when `large_meeting = true` and `remote_attendees = true`  
- Excludes presentation/training-specific devices  
- Cannot override core lighting/occupancy requirements  
- Fails if extra devices (c, y, e, x) are enabled

## Output
Final on-list with [a, b, d, f] enabled and verified
