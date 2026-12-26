---
name: dependency-fp08-r11
description: |
  Resolve door positions after wall network and room boundary generation
---

# Resolve Door Positions After Wall Network and Room Boundaries

## Purpose
Locate scheduled openings in model coordinates using pre-established wall networks and room boundaries

## When to Use
After completing wall network construction (via [reuse skill: wall-network-and-room-boundary-generation | when: wall axes processed | provides: wall network and room boundaries]) and before scheduling openings in wall solids

## Inputs / Expected Context
- `walls_with_openings` from cut openings operation

## Workflow
1. [reuse skill: wall-network-and-room-boundary-generation | when: wall axes processed | provides: wall network and room boundaries]
2. Execute `resolve_door_positions` to map openings to model coordinates

## Verification
Confirm presence of `door_positions` in confirmed inventory

## Constraints / Guardrails
- Requires completed wall network and room boundaries
- Must follow `cut_openings` (producing `walls_with_openings`)
- Cannot proceed without valid `walls_with_openings` input

## Output
- `door_positions` (scheduled openings in model coordinates)
