---
name: state-prediction-r08-h06
description: |
  Predicts track map changes after button presses using relationship-analyzer for inspection pair analysis.
---

# State Prediction R08 H06

## Purpose
Analyzes button press effects on track maps by evaluating inspection pair relationships through a reusable relationship analyzer.

## When to Use
When evaluating track map modifications from button presses with specific inspection pairs.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press track map state
- Button action (add/remove track)

## Workflow
1. Evaluate inspection pair relationship for each pair using relationship-analyzer:
   - [reuse skill: relationship-analyzer | when: K1 (AB) | provides: relationship and edit]
   - [reuse skill: relationship-analyzer | when: K2 (CD) | provides: relationship and edit]
   - [reuse skill: relationship-analyzer | when: K3 (BE) | provides: relationship and edit]

2. Apply track edits based on relationship-analyzer's output:
   - For direct relationships: Remove the track between the stations
   - For indirect relationships: Remove the track if it exists; add it if it doesn't
   - For disconnected relationships: Add the track between the stations

3. Maintain existing tracks unless explicitly modified by inspection pair rules

4. Verify changes match expected post-press state

## Verification
Confirm track modifications align with inspection pair rules and button action effects.

## Constraints / Guardrails
- Only applies to inspection pairs with defined relationships
- Assumes track existence for direct relationship removals
- Preserves other track modifications from other inspection pairs

## Output
Track map state after button press with applied modifications
