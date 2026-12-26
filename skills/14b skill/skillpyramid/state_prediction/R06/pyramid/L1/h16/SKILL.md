---
name: state-prediction-r06-h16
description: |
  **Skill for H16:** Predicts track modifications for K1, K2, and K3 button presses based on inspection pair relationships
---

# K3 Button Action for BE Inspection Pair

## Purpose
Modify the BE track based on the pre-press relationship between B and E stations using a standardized rule

## When to Use
When pressing button K3 (inspection pair BE) and needing to determine the track edit operation

## Inputs / Expected Context
- Current track map state
- Relationship status between B and E (direct, indirect, disconnected)

## Workflow
[reuse skill: k3-be-relationship-edit | when: pressing K3 | provides: modify BE track based on B-E relationship state]

## Verification
- Direct relationship: BE track is removed from the map
- Indirect relationship: BE track is added to the map
- Disconnected relationship: A track connected to B or E is removed from the map

## Constraints / Guardrails
- Only applies to K3 button and BE inspection pair
- Does not modify tracks unrelated to B or E
- Relationship status must be determined before button press

## Output
- Modified track map with BE track added/removed or connected track removed based on pre-press relationship

# K1 and K2 Button Actions

## Purpose
Modify tracks based on inspection pair relationships for K1 (AB) and K2 (CD)

## When to Use
When pressing buttons K1 or K2 and needing to determine the track edit operation

## Inputs / Expected Context
- Current track map state
- Relationship status between inspection pair stations

## Workflow
- **K1 (AB):**
  - If AB is disconnected, add AB track
  - If AB is direct, remove AE track (unrelated to AB inspection pair)
- **K2 (CD):**
  - If CD is direct, add BC track

## Verification
- K1: AB track added when disconnected, AE track removed when AB is direct
- K2: BC track added when CD is direct

## Constraints / Guardrails
- K1's AE removal when AB is direct lacks clear connection to AB inspection pair
- K2's BC addition when CD is direct may be context-dependent

## Output
- Modified track map with AB/BC tracks added or AE track removed based on inspection pair relationships
