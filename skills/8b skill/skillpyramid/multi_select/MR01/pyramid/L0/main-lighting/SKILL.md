---
name: main-lighting
description: |
  Required foundational lighting for all meetings
---

# Main Lighting

## Purpose
Ensures visibility and basic room illumination for all meeting types.

## When to Use
Always required for any meeting setup, regardless of specific attributes.

## Inputs / Expected Context
No specific inputs; activation is mandatory for all room reservations.

## Workflow
[reuse skill: main-lighting | when: lighting activation | provides: basic illumination]
Enable device 'a' (Main lighting) as the first step in any room setup process.

## Verification
Confirm 'a' is present in the on-list before proceeding with other devices.

## Constraints / Guardrails
Mandatory inclusion with no exceptions. Cannot be omitted or substituted.

## Output
Basic lighting configuration for the room.
