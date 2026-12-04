---
name: state-prediction-r04-h11
description: |
  Skill Output with track toggle delegation
---

# State Prediction H11 with Track Toggle Reuse

## Purpose
Execute button press actions while delegating track toggling to the shared inspection pair mechanism

## When to Use
When processing button presses for K1, K2, or K3 in state prediction scenarios requiring track modification

## Inputs / Expected Context
- Current track map state
- Button press action (K1, K2, or K3)
- Inspection pair relationship classification (direct/indirect/disconnected)

## Workflow
1. [reuse skill: track-toggle-inspection-pair | when: button press executed | provides: track toggle based on relationship]
2. Verify the toggle operation completed successfully
3. Note any secondary track modifications (e.g., AB removal in step 4) as unhandled edge cases

## Verification
Confirm the inspection pair's track state was toggled according to the pre-press relationship classification

## Constraints / Guardrails
- Does not handle secondary track modifications (e.g., AB removal in step 4)
- Assumes inspection pair relationship classification is accurate
- Limited to toggle operations for the assigned inspection pair

## Output
Track between inspection pair is toggled based on pre-press relationship state, with any secondary modifications noted as unhandled cases
