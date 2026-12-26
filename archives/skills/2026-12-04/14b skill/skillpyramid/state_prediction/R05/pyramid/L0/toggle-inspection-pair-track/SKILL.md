---
name: toggle-inspection-pair-track
description: |
  Toggle track presence between inspection pair stations based on relationship state
---

# Toggle Inspection Pair Track

## Purpose
Toggle the presence of a track between two stations assigned to a button press, based on their current relationship state (direct/indirect/disconnected).

## When to Use
When a button press is made for an inspection pair (AB/CD/BE) and the goal is to modify the track between those stations according to their connectivity state.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB/CD/BE)
- Relationship classification of the pair (direct, indirect, disconnected)

## Workflow
1. Identify the inspection pair assigned to the button press (AB/CD/BE)
2. Check the relationship state between the pair's stations:
   - If **direct** (track exists), remove the track
   - If **indirect** or **disconnected**, add a track between the pair (or via intermediate station if disconnected)
   [reuse skill: toggle-inspection-pair-track | when: track toggle operation | provides: atomic track modification]

## Verification
- Confirm the track between the inspection pair is toggled (removed if present, added if absent)
- For disconnected states, verify a connecting track is added (direct or via intermediate station)

## Constraints / Guardrails
- This skill assumes the inspection pair is correctly mapped to the button
- Does not handle edge cases where button presses affect unrelated tracks
- Does not resolve ambiguities in indirect relationship handling (add direct track vs. modify intermediate path)

## Output
- Updated track map with the inspection pair's track toggled based on relationship state
