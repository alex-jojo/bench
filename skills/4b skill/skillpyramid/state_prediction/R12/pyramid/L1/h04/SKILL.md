---
name: state-prediction-r12-h04
description: |
  **Skill Output:**
---

**Skill Output:**  
Applies track edits for inspection pairs (AB, CD, BE) based on pre-press relationship (direct/indirect/disconnected) using the button-press-track-edit skill. Adjusts track connectivity to achieve desired states for each button press.

**Rules Applied:**  
- Uses [reuse skill: button-press-track-edit | when: inspection pair | provides: track edit based on relationship] for all button presses (K1-AB, K2-CD, K3-BE).

**Trajectory Evidence:**  
- **H04**: Steps 1, 2, 3, 4, 5, 6, 7 now delegate to button-press-track-edit for consistent relationship-driven edits.  
- The final reward of 0 indicates the goal was not reached within the budget, likely due to incorrect track additions/removals.

**Conclusion:**  
Relies on button-press-track-edit for consistent relationship-based track edits, resolving inconsistencies in original behavior.

# State Prediction - H04

## Purpose
Applies track edits for inspection pairs (AB, CD, BE) based on pre-press relationship (direct/indirect/disconnected) using the button-press-track-edit skill.

## When to Use
When a button press requires adjusting track connectivity based on the current state of the inspection pair's relationship.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state

## Workflow
1. For each inspection pair (AB, CD, BE):
   a. Determine the pre-press relationship (direct/indirect/disconnected).
   b. [reuse skill: button-press-track-edit | when: inspection pair | provides: track edit based on relationship]
2. Update the track map state with the applied edits.

## Verification
Check if the track map state reflects the desired connectivity after edits based on the pre-press relationship.

## Constraints / Guardrails
- Edits must be based solely on the pre-press relationship of the inspection pair.
- No additional factors (e.g., other tracks) should influence the edit decision.
- The edit must target a track that directly or indirectly connects the inspection pair stations.

## Output
Modified track map state with applied track edits based on pre-press relationships for all inspection pairs.
