---
name: state-prediction-q06-h18
description: |
  When to use state-prediction-q06-h18.
---

# State Prediction Q06 H18

## Purpose  
Implement key press rearrangement rules using a generalized card rearrangement method.

## When to Use  
When applying specific key press actions (K1, K2, K3) with color-based branch types (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Inputs / Expected Context  
- Current 6-card queue state  
- Key pressed (K1, K2, or K3)  
- Color assigned to the key (G, B, or R)  

## Workflow  
1. [reuse skill: card-rearrangement-based-on-branch | when: key press and color branch determined | provides: card rearrangement logic]  
2. Verify that the action aligns with the branch type and color-specific rules  
3. Ensure the queue state reflects the expected rearrangement  

## Verification  
- Confirm that the action aligns with the branch type and color-specific rules  
- Ensure the queue state reflects the expected rearrangement  

## Constraints / Guardrails  
- Apply same rearrangement rule for identical key-color-branch combinations  
- Maintain 6 distinct cards in the queue  
- Use exact position mapping for card swaps/moves  

## Output  
Rearranged 6-card queue state after applying the determined action for the key press.
