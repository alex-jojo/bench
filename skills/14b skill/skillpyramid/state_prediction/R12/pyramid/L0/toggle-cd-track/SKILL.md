---
name: toggle-cd-track
description: |
  Toggle CD track presence based on pre-press relationship between C and D
---

# Toggle CD Track Based on Connectivity

## Purpose
Toggle the presence of the CD track by removing it if directly connected, or adding it if disconnected/indirectly connected between C and D.

## When to Use
When button K2 is pressed and the inspection pair CD is in a pre-press relationship state (direct, indirect, or disconnected).

## Inputs / Expected Context
- Current track map state
- Pre-press relationship status of C and D (direct, indirect, or disconnected)

## Workflow
1. [reuse skill: toggle-cd-track | when: K2 button press | provides: CD track toggle operation]
2. Evaluate the relationship between stations C and D before the button press:
   - If a direct track CD exists, remove it.
   - If no direct track exists (disconnected or indirect), add the CD track.

## Verification
- Confirm that the CD track is removed when it was directly present.
- Confirm that the CD track is added when it was absent or only indirectly connected.

## Constraints / Guardrails
- Only applies to button K2 and inspection pair CD.
- Does not consider other tracks or stations beyond C and D.

## Output
- Modified track map with CD track either added or removed based on pre-press relationship.
