---
name: state-prediction-r05-h09
description: |
  Skill: Toggle Track Between Inspection Pair Stations (with shared logic)
---

### Skill: Toggle Inspection Pair Track (Delegated)

## Purpose
Delegate track toggling between inspection pair stations to a shared lower-level capability.

## When to Use
When a button press is made for an inspection pair (AB/CD/BE) and the goal is to modify the track between those stations according to their connectivity state.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB/CD/BE)
- Relationship classification of the pair (direct, indirect, disconnected)

## Workflow
[reuse skill: toggle-inspection-pair-track | when: button press for inspection pair | provides: toggle track based on relationship state]

## Verification
- Confirm the track between the inspection pair is toggled (removed if present, added if absent)
- For disconnected states, verify a connecting track is added (direct or via intermediate station)

## Constraints / Guardrails
- This skill assumes the inspection pair is correctly mapped to the button
- Does not handle edge cases where button presses affect unrelated tracks
- Does not resolve ambiguities in indirect relationship handling (add direct track vs. modify intermediate path)

## Output
- Updated track map with the inspection pair's track toggled based on relationship state
