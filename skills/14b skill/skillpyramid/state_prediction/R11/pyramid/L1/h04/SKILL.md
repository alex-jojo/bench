---
name: state-prediction-r11-h04
description: |
  Provisional Skill for Instance H04 with Track Toggle Reuse
---

# Provisional Skill for Instance H04

## Purpose
Predict track changes after button presses using a shared toggle mechanism with H04-specific overrides for edge cases.

## When to Use
When executing button presses (K1, K2, K3) in the context of H04's observed track modification patterns.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB, CD, or BE)
- Relationship status of the inspection pair (direct, indirect, disconnected)

## Workflow
1. [reuse skill: track-toggle-inspection-pair | when: button press for K1/K2/K3 | provides: toggle track between assigned inspection pair]
2. Apply H04-specific overrides if the inspection pair's relationship matches known conditions:
   - If K1 (AB) is disconnected: remove CD instead of toggling AB
   - If K2 (CD) is disconnected: add DE instead of toggling CD
   - If K3 (BE) is direct: add AC instead of toggling BE

## Verification
- Confirm track toggle between inspection pair stations via reuse reference
- Validate H04-specific overrides match observed behavior (e.g., K1 removes CD when A-B are disconnected)

## Constraints / Guardrails
- Overrides only apply to H04's observed conditions (A-B disconnected, C-D disconnected, B-E direct)
- Does not generalize to other relationship states or inspection pairs
- Preserves original workflow structure with explicit reuse reference

## Output
Track state changes according to shared toggle mechanism with H04-specific modifications for tested conditions
