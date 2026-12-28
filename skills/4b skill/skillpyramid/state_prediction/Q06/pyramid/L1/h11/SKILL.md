---
name: state-prediction-q06-h11
description: |
  Predicts card rearrangement trajectories based on key color and position cases using standardized rearrangement logic.
---

# State Prediction Q06 H11

## Purpose  
Predict card rearrangement outcomes for key presses based on color-assigned branches and position cases.

## When to Use  
When analyzing trajectories for keys K1 (green), K2 (blue), and K3 (red) with determined branch types (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Inputs / Expected Context  
- Current queue state (6-card sequence)  
- Key pressed (K1, K2, or K3)  
- Color assigned to the key (G, B, or R)  

## Workflow  
[reuse skill: card-rearrangement-based-on-branch | when: key press and branch determined | provides: standardized card rearrangement logic]

## Verification  
- Confirm that the action aligns with the branch type and color-specific rules  
- Ensure the queue state reflects the expected rearrangement  

## Constraints / Guardrails  
- Apply same rearrangement rule for identical key-color-branch combinations  
- Maintain 6 distinct cards in the queue  
- Use exact position mapping for card swaps/moves  

## Output  
Rearranged 6-card queue state after applying the determined action for the key press.
