---
name: state-prediction-r04-h20
description: |
  Skill: Button Press Effects on Track Map (using track toggle inspection pair)
---

# Button Press Effects on Track Map

## Purpose
Execute button press actions by toggling the track between assigned inspection pairs (AB, CD, BE) based on their pre-press relationship state.

## When to Use
When processing button presses (K1, K2, K3) that target specific inspection pairs, and the track map needs to be updated according to the relationship classification (direct/indirect/disconnected).

## Inputs / Expected Context
- Current track map state
- Button press action (K1, K2, or K3)
- Relationship classification of the inspection pair (direct/indirect/disconnected)

## Workflow
1. [reuse skill: track-toggle-inspection-pair | when: button press occurs | provides: toggle track based on relationship]
2. Apply the resulting track modification from the inspection pair toggle
3. Note: This skill assumes the inspection pair relationship classification is accurate and does not handle secondary track modifications

## Verification
Confirm the track between the inspection pair is toggled (present if absent, absent if present) after the button press, while ignoring any unrelated track changes.

## Constraints / Guardrails
- Does not handle secondary track modifications (e.g., adding unrelated tracks like CE/DE) - observed in H20 steps 2 and 4
- Assumes inspection pair relationship classification is accurate (as per the shared toggle logic)
- Does not account for conflicting behaviors in untested scenarios

## Output
Track between inspection pair is toggled based on pre-press relationship state, with potential for unrelated track modifications in untested cases
