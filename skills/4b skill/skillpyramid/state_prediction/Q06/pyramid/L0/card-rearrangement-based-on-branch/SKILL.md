---
name: card-rearrangement-based-on-branch
description: |
  General rule for rearranging cards based on key color and position cases (BOTH_LEFT, BOTH_RIGHT, SPLIT) by swapping or moving cards between halves
---

# Card Rearrangement Based on Branch  

## Purpose  
Apply standardized card rearrangement logic based on key color and position cases to achieve target states.  

## When to Use  
When a key press is made and the color-assigned branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) is determined.  

## Inputs / Expected Context  
- Current queue state (6-card sequence)  
- Key pressed (K1, K2, or K3)  
- Color assigned to the key (G, B, or R)  

## Workflow  
[reuse skill: state-prediction-q06-h01 | when: key press and branch determined | provides: rearrangement based on branch]  

## Verification  
- Confirm that the action aligns with the branch type and color-specific rules  
- Ensure the queue state reflects the expected rearrangement  

## Constraints / Guardrails  
- Apply same rearrangement rule for identical key-color-branch combinations  
- Maintain 6 distinct cards in the queue  
- Use exact position mapping for card swaps/moves  

## Output  
Rearranged 6-card queue state after applying the determined action for the key press.
