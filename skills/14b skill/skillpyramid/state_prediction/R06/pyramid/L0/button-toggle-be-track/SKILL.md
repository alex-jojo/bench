---
name: button-toggle-be-track
description: |
  Toggle the presence of the BE track when K3 is pressed
---

# Button Toggle for BE Track

## Purpose
Toggle the direct presence of the BE track between stations B and E when the K3 button is pressed.

## When to Use
Use when the K3 button is pressed and the goal is to add or remove the BE track based on its current state.

## Inputs / Expected Context
- Current track map state (presence/absence of BE track)
- Button press action: K3 (BE)

## Workflow
1. Check if the BE track is directly present in the current map.
2. If present, remove the BE track.
3. If absent, add the BE track.
4. Leave all other tracks unchanged.

## Verification
Confirm that the BE track is toggled (added if absent, removed if present) after the button press.

## Constraints / Guardrails
- This skill only affects the BE track and does not interact with other tracks.
- The toggle behavior is consistent regardless of other tracks' states.

## Output
The BE track is toggled between presence and absence in the map.
