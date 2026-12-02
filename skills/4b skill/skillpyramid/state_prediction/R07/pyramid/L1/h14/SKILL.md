---
name: state-prediction-r07-h14
description: |
  Predicts track map changes after button presses based on inspection pair states using reusable track toggling logic.
---

# State Prediction for Inspection Pairs

## Purpose
Predicts how button presses affect track maps by leveraging a reusable track toggling mechanism for inspection pairs (AB, CD, BE).

## When to Use
- When analyzing button press effects on track maps with inspection pairs (AB, CD, BE).
- When the button's impact depends on the current track state.

## Inputs / Expected Context
- Current track map state (which tracks are present).
- Inspection pair associated with the button press (AB, CD, BE).
- Button press action (K1, K2, K3).

## Workflow
1. Identify the inspection pair (AB, CD, BE) associated with the button press.
2. [reuse skill: track-toggle-between-pairs | when: button press executed | provides: track toggle between inspection pair stations]
3. Analyze resulting track map state for direct/indirect/disconnected relationships.
4. Document anomalies (e.g., unexpected track additions like DE for K3).

## Verification
- Confirm track toggle matches inspection pair's stations.
- Validate that the toggle operation aligns with the current track state.
- Ensure anomalies (e.g., DE for K3) are noted as context-dependent.

## Constraints / Guardrails
- Button effects are context-sensitive and depend on track map state.
- Inspection pairs (AB, CD, BE) are primary targets, but anomalies may occur.
- Reuse skill assumes consistency unless contradicted by evidence.

## Output
- Updated track map with toggled inspection pair track.
- Analysis of direct/indirect/disconnected relationships post-press.
- Documentation of anomalous track modifications.
