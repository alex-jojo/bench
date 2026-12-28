---
name: state-prediction-q06-h17
description: |
  **Skill Output:**
---

**Skill Output:**  
Delegates card rearrangement logic to a general rule-based skill for consistent key-color-position handling.

# State Prediction Q06 H17

## Purpose  
Delegate card rearrangement logic to a general rule-based skill for consistent key-color-position handling.

## When to Use  
When a key press is made and the color-assigned branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) is determined.

## Inputs / Expected Context  
- Current queue state (6-card sequence)  
- Key pressed (K1, K2, or K3)  
- Color assigned to the key (G, B, or R)  

## Workflow  
1. [reuse skill: card-rearrangement-based-on-branch | when: key press and color branch determined | provides: card rearrangement logic]  
2. Generate new queue state based on the applied rearrangement rules.

## Verification  
- Confirm that the action aligns with the branch type and color-specific rules  
- Ensure the queue state reflects the expected rearrangement  

## Constraints / Guardrails  
- Apply same rearrangement rule for identical key-color-branch combinations  
- Maintain 6 distinct cards in the queue  
- Use exact position mapping for card swaps/moves  

## Output  
Rearranged 6-card queue state after applying the determined action for the key press.
