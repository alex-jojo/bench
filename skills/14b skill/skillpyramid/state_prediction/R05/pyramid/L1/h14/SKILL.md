---
name: state-prediction-r05-h14
description: |
  Skill: Button Press Effects Based on Pair Relationship (uses toggle-inspection-pair-track)
---

# Button Press Effects Based on Pair Relationship

## Purpose
Apply button press effects to modify tracks between inspection pairs (AB/CD/BE) based on the stations' relationship state (direct/indirect/disconnected), delegating core logic to a shared capability.

## When to Use
When a button press is made for an inspection pair (AB/CD/BE) and the goal is to modify the track between those stations according to their connectivity state.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB/CD/BE)
- Relationship classification of the pair (direct, indirect, disconnected)

## Workflow
1. [reuse skill: toggle-inspection-pair-track | when: button press for inspection pair | provides: track toggle based on relationship state]
2. Verify the updated track map reflects the toggled state (removed if direct, added if absent)
3. For disconnected states, verify a connecting track is added (direct or via intermediate station)

## Verification
- Confirm the track between the inspection pair is toggled (removed if present, added if absent)
- For disconnected states, verify a connecting track is added (direct or via intermediate station)

## Constraints / Guardrails
- K1 (AB) exhibits inconsistent behavior when direct/indirect (e.g., Step 5 adds DE instead of removing AB)
- K1's indirect handling may involve removing connected tracks (e.g., Step 2 removes AC) rather than adding direct tracks
- This skill assumes inspection pairs are correctly mapped to buttons but does not resolve ambiguities in indirect relationship handling

## Output
- Updated track map with the inspection pair's track toggled based on relationship state
