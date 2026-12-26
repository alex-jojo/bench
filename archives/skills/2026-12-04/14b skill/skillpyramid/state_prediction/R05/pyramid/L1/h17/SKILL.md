---
name: state-prediction-r05-h17
description: |
  Provisional Skill for Trajectory H17 with shared toggle logic
---

# Provisional Skill for Trajectory H17

## Purpose
Analyze button press effects on track map states with focus on inspection pair consistency, using a shared toggle mechanism for confirmed cases

## When to Use
When analyzing trajectory H17's button press outcomes, particularly for K3 (BE) where track toggling is confirmed, and for K2/K1 where inconsistencies require further validation

## Inputs / Expected Context
- Current track map state
- Button press action (K1/K2/K3)
- Inspection pair assignments (AB/CD/BE)
- Relationship classification of stations (direct/indirect/disconnected)

## Workflow
1. For K3 (BE) presses:
   [reuse skill: toggle-inspection-pair-track | when: BE button press | provides: track toggle based on relationship state]
2. For K2 (CD) and K1 (AB) presses:
   - Verify inspection pair alignment with actual track modifications
   - Note discrepancies where observed effects (e.g., BC track addition) conflict with expected CD/AB toggling

## Verification
- For K3 (BE): Confirm track toggling matches toggle-inspection-pair-track's expected behavior
- For K2/K1: Document inconsistencies between button assignments and observed track modifications

## Constraints / Guardrails
- Reuse reference only applies to K3 (BE) where behavior is consistent
- K2/K1 require additional testing due to observed anomalies
- Does not resolve ambiguities in indirect relationship handling

## Output
- Analysis of button press effects with:
  - Confirmed K3 (BE) track toggling via shared mechanism
  - Flagged inconsistencies for K2/K1 requiring further validation
