---
name: state-prediction-q06-h01
description: |
  **Skill Output:**
---

**Skill Output:**

Applies standardized card rearrangement logic for key presses based on color and position cases, delegating to the general rearrangement skill.

# State Prediction Q06 H01  

## Purpose  
Use standardized card rearrangement rules for key presses, delegating to the general rearrangement skill for consistent behavior.

## When to Use  
When a key press is made and the color-assigned branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) is determined.

## Inputs / Expected Context  
- Current queue state (6-card sequence)  
- Key pressed (K1, K2, or K3)  
- Color assigned to the key (G, B, or R)  

## Workflow  
[reuse skill: card-rearrangement-based-on-branch | when: key press and branch determined | provides: rearrangement based on branch]  
Apply the general card rearrangement rule for the determined key color and position case.  

## Verification  
- Confirm that the action aligns with the branch type and color-specific rules  
- Ensure the queue state reflects the expected rearrangement  

## Constraints / Guardrails  
- Apply same rearrangement rule for identical key-color-branch combinations  
- Maintain 6 distinct cards in the queue  
- Use exact position mapping for card swaps/moves  

## Output  
Rearranged 6-card queue state after applying the determined action for the key press.
