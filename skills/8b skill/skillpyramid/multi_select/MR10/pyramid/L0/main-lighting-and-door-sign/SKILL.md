---
name: main-lighting-and-door-sign
description: |
  Provides essential room setup with main lighting and door occupancy indication
---

# Main Lighting and Door Occupancy Sign Setup

## Purpose
Enables foundational room preparation with main lighting and door occupancy sign for all event types.

## When to Use
- When preparing any room for events, meetings, or training sessions
- As a prerequisite for all other device configurations

## Inputs / Expected Context
- Room booking request
- No specific attribute dependencies (always required)

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: room preparation | provides: foundational setup]
2. Enable Main lighting (a) for basic room illumination
3. Enable Door occupancy sign (b) to indicate room availability
4. Confirm readiness with final check

## Verification
- Main lighting (a) and Door occupancy sign (b) are enabled in the on-list
- No conditional exceptions based on attributes
- Required for all room preparation scenarios

## Constraints / Guardrails
- Always required regardless of event type or attributes
- Must be enabled before any other devices
- Cannot be omitted without violating foundational setup policy
- No optional configurations for these core devices

## Output
Confirmed room preparation with essential lighting and occupancy indication
