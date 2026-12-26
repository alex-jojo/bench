---
name: state-prediction-r04-h02
description: |
  Provisional Skill for Instance with Track Toggle Delegation
---

# Track Toggle Delegation for Inspection Pairs

## Purpose
Delegate track toggling for inspection pairs (AB, CD, BE) to the shared "track-toggle-inspection-pair" skill while handling exceptions and secondary effects.

## When to Use
When a button press (K1, K2, or K3) is executed, and the inspection pair's relationship needs evaluation before toggling the track.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB for K1, CD for K2, BE for K3)
- Relationship classification of the pair (direct/indirect/disconnected)

## Workflow
1. [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle based on pre-press relationship]
2. For K1 (AB): Toggle AB track based on direct/indirect/disconnected state.
3. For K2 (CD): Toggle CD track based on relationship classification, with potential data inconsistencies observed.
4. For K3 (BE): Toggle BE track based on relationship classification, with secondary track modifications (e.g., DE) noted as edge cases.

## Verification
Confirm the track between the inspection pair is toggled (present ↔ absent) after the button press, per relationship classification.

## Constraints / Guardrails
- Does not handle secondary track modifications (e.g., adding unrelated tracks like CE/DE)
- K2's behavior may not align with toggle logic due to observed data inconsistencies
- Assumes accurate relationship classification for inspection pairs

## Output
Track between inspection pair is toggled based on pre-press relationship state, with exceptions for K2 and secondary effects documented
