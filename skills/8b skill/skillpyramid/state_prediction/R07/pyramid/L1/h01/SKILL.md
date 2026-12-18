---
name: state-prediction-r07-h01
description: |
  Determines pre-press relationship by checking inspection pair track presence after toggling via reusable core action
---

# Button Effect and Pre-Press Relationship Classification

## Purpose
Classifies the pre-press relationship (direct/indirect/disconnected) between inspection pair stations after applying the core toggle action.

## When to Use
When analyzing button press effects on track connectivity, using the reusable toggle operation for inspection pairs.

## Inputs / Expected Context
- Inspection pair (e.g., "AB", "CD", "BE")
- Current map state (track presence)
- Button action (K1, K2, K3)

## Workflow
1. [reuse skill: toggle-inspection-pair-track | when: inspection pair known | provides: track toggle]
2. After toggling, check the presence of the inspection pair track:
   - If present → direct relationship
   - If absent but stations connected via other tracks → indirect relationship
   - If no route exists → disconnected
3. Document the pre-press relationship classification

## Verification
- Confirm track toggle matches inspection pair
- Validate relationship classification against updated map state
- Ensure no unintended track modifications

## Constraints / Guardrails
- Relies on the toggle operation to maintain map state consistency
- Assumes inspection pair tracks are the only modified elements
- Does not handle indirect track removal anomalies

## Output
Classification of pre-press relationship (direct/indirect/disconnected) for the inspection pair
