---
name: state-prediction-r12-h18
description: |
  Provisional Skill for Trajectory H18 with CD Track Toggle Reuse
---

# Provisional Skill for Trajectory H18

## Purpose
Predict track map changes for button presses in trajectory H18, with specialized logic for K1/K3 and shared CD toggle logic via reuse.

## When to Use
When executing button presses (K1, K2, K3) in trajectory H18 to predict resulting track map states, particularly when CD track toggling requires relationship state analysis.

## Inputs / Expected Context
- Current track map state
- Relationship classification of inspected station pairs (direct/indirect/disconnected)
- Button press action (K1, K2, or K3)

## Workflow
1. For K1 (AB) presses:
   - Toggle presence of track AB directly
   - Note: Conflicting observations exist where K1 affected other tracks (e.g., AE in step 1)

2. For K3 (BE) presses:
   - Toggle presence of track BE directly
   - Note: Conflicting observations exist where K3 affected CD (step 3/5)

3. For K2 (CD) presses:
   [reuse skill: toggle-cd-track-based-on-relationship | when: K2 button pressed | provides: CD track toggle based on relationship state]

## Verification
- Confirm track changes match expected outcomes:
  - K1: AB track presence flipped
  - K3: BE track presence flipped
  - K2: CD track presence flipped based on pre-press relationship state

## Constraints / Guardrails
- K1/K3 may have unverified side effects on other tracks (AE, AD)
- K2 behavior depends on relationship classification of C/D
- No guarantees for untested scenarios (e.g., K1 affecting AE)

## Output
Predicted track map state after button press execution, with CD toggling handled via shared atomic skill for K2 presses
