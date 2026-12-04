---
name: state-prediction-r12-h12
description: |
  Skill: Toggle Inspection Pair Track with CD Delegation
---

# Toggle Inspection Pair Track with CD Delegation

## Purpose
Toggle the track between the inspection pair's stations for K2 (CD) using a shared atomic skill, while maintaining rules for other buttons (K1, K3).

## When to Use
When any inspection button (K1, K2, K3) is pressed to toggle tracks between their assigned stations.

## Inputs / Expected Context
- Current track map state
- Inspection button pressed (K1, K2, or K3)
- Relationship classification of the inspection pair (direct/indirect/disconnected)

## Workflow
1. If K2 (CD) is pressed:
   [reuse skill: toggle-cd-track-based-on-relationship | when: K2 button press | provides: toggle CD track based on pre-press relationship]
2. If K1 (AB) or K3 (BE) is pressed:
   - Follow original toggle logic (add track if absent, remove if present)
   - Note: Inconsistencies may occur (e.g., K1 step 2 adds AE instead of AB)

## Verification
- For K2: Confirm CD track presence is flipped (added if absent, removed if present).
- For K1/K3: Verify track toggling matches expected behavior, noting unresolved inconsistencies.

## Constraints / Guardrails
- K2 toggling is strictly governed by the shared skill and relationship state.
- K1/K3 toggling retains original behavior with noted exceptions.

## Output
- For K2: CD track toggled based on pre-press relationship state.
- For K1/K3: Track toggled between inspection pair stations (with potential inconsistencies).
