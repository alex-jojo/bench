---
name: state-prediction-q06-h15
description: |
  Identifies card rearrangement outcomes based on key color and position cases by delegating to a generalized rule for card manipulation.
---

# State Prediction Q06 H15

## Purpose  
Determine the outcome of a key press by applying standardized card rearrangement logic based on key color and position cases.

## When to Use  
When a key press is made and the color-assigned branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) is determined.

## Inputs / Expected Context  
- Current queue state (6-card sequence)  
- Key pressed (K1, K2, or K3)  
- Color assigned to the key (G, B, or R)  

## Workflow  
1. [reuse skill: card-rearrangement-based-on-branch | when: key press and color/branch determined | provides: rearranged queue state]

## Verification  
- Confirm that the action aligns with the branch type and color-specific rules  
- Ensure the queue state reflects the expected rearrangement  

## Constraints / Guardrails  
- Apply same rearrangement rule for identical key-color-branch combinations  
- Maintain 6 distinct cards in the queue  
- Use exact position mapping for card swaps/moves  

## Output  
Rearranged 6-card queue state after applying the determined action for the key press.
