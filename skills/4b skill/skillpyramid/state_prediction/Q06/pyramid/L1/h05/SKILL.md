---
name: state-prediction-q06-h05
description: |
  **Skill Output:**
---

**Skill Output:**

Applies color-specific rearrangement rules for key presses by delegating to the general card rearrangement logic.

# State Prediction Q06 H05

## Purpose  
Execute color-based card rearrangement for key presses using standardized logic.

## When to Use  
When a key press (K1, K2, K3) is made with associated color rules requiring card position adjustments.

## Inputs / Expected Context  
- Current queue state (6-card sequence)  
- Key pressed (K1, K2, or K3)  
- Color assigned to the key (G, B, or R)  

## Workflow  
1. Identify the key color (G/B/R) and determine the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on card positions.  
2. [reuse skill: card-rearrangement-based-on-branch | when: key color and branch | provides: rearranged queue state]  
3. Use the output queue state for subsequent analysis or target tracking.  

## Verification  
- Confirm the queue state reflects the expected rearrangement from the general rule.  
- Ensure the action aligns with the branch type and color-specific rules.  

## Constraints / Guardrails  
- Delegates to general rearrangement logic for consistent card movement.  
- Maintains 6 distinct cards in the queue.  
- Applies same rearrangement rule for identical key-color-branch combinations.  

## Output  
Rearranged 6-card queue state after applying the determined action for the key press.
