---
name: device-requirements-large-meeting-remote-breakout
description: |
  Configures devices for large meetings with remote attendees and breakout groups, relying on foundational room setup
---

# Device Requirements for Large Meetings with Remote Attendees and Breakout Groups

## Purpose
Enables video conferencing and collaborative tools for large meetings with remote participants and breakout groups, building on foundational room setup.

## When to Use
- When organizing large meetings with remote attendees and breakout groups
- After completing the main-lighting-and-door-sign setup as a prerequisite

## Inputs / Expected Context
- Room booking request specifying `large_meeting` and `remote_attendees` as true
- `breakout_groups` attribute indicating need for collaborative tools

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: preparing room | provides: basic lighting and occupancy sign]
2. Enable video conferencing terminal (d) to support remote attendees  
3. Enable shared whiteboard link (f) to facilitate breakout groups  
4. Confirm readiness with final check  

## Verification
- Reused skill's devices (a, b) are included in the on-list  
- Video conferencing terminal (d) and shared whiteboard link (f) are enabled as required  
- No conditional exceptions based on attributes  

## Constraints / Guardrails
- Always requires foundational lighting/occupancy setup via reused skill  
- Video conferencing terminal (d) and shared whiteboard link (f) depend on specific attributes  
- Must be enabled after basic room preparation  
- Cannot omit reused skill's devices without violating foundational setup policy

## Output
Confirmed device configuration for large meetings with remote attendees and breakout groups, including foundational room setup
