---
name: state-prediction-r07-h20
description: |
  Predicts track map changes after a button press by leveraging a reusable track toggle mechanism for inspection pairs, while noting inconsistencies in K1's behavior.
---

# State Prediction for Button Presses

## Purpose
Predicts the track map state after a button press by using a reusable track toggle mechanism for inspection pairs, while accounting for known inconsistencies in K1's behavior.

## When to Use
- When analyzing button press effects on track maps involving inspection pairs (AB, CD, BE).
- When resolving discrepancies between observed track modifications and expected pair-based toggling.

## Inputs / Expected Context
- Current track map state (which tracks are present).
- Inspection pair associated with the button press (AB, CD, BE).
- Observed anomalies in track modification patterns (e.g., K1 adding CE).

## Workflow
1. Identify the inspection pair for the button press (K1: AB, K2: CD, K3: BE).
2. [reuse skill: track-toggle-between-pairs | when: inspection pair identified | provides: track toggle between pair stations]
3. Verify that the toggle operation aligns with the inspection pair's mapping, noting that K1's action (adding CE) deviates from the expected pair-based logic.
4. Document anomalies and ensure the track map is updated consistently with the toggle mechanism.

## Verification
- Confirm that the track between the inspection pair's stations is toggled based on its presence in the track map.
- Validate that K1's unexpected modification of CE is acknowledged as an anomaly, while other pairs (K2, K3) follow the expected pattern.

## Constraints / Guardrails
- The toggle mechanism assumes consistency in button effects unless contradicted by evidence.
- Inspection pairs (AB, CD, BE) are primary targets, but anomalies (e.g., modifying unrelated tracks) may occur in some states.
- The skill preserves the observed inconsistency with K1's action as a known edge case.

## Output
- A track map updated with the toggled track between the inspection pair's stations, with documentation of anomalies in K1's behavior.
