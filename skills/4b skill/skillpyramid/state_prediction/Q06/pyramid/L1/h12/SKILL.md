---
name: state-prediction-q06-h12
description: |
  **Skill Output:**
---

**Skill Output:**  
The rearrangement rules for keys K1, K2, and K3 are as follows:  

- **K1 (Green):**  
  - **SPLIT:** Move the green card in the second half (positions 4–6) to the end of the queue. The card in the first half (positions 1–3) remains unchanged.  
  - **Example:** In trajectory H12, pressing K1 on a split green configuration (G89 in 1, G10 in 4) moves G10 to position 6.  

- **K3 (Red):**  
  - **SPLIT:** Move both red cards one position to the right. The card in the first half (positions 1–3) moves to the second half, and the card in the second half (positions 4–6) moves to the end.  
  - **BOTH_RIGHT:** Swap the two red cards in the second half.  
  - **Example:** In trajectory H12, pressing K3 on a split red configuration (R69 in 3, R1 in 4) shifts them to positions 4 and 5. Pressing K3 on both red cards in the second half (R69 in 4, R1 in 5) swaps them to positions 4 and 6.  

- **K2 (Blue):**  
  - **SPLIT:** Move both blue cards one position to the left. The card in the second half (positions 4–6) moves to the first half, and the card in the first half (positions 1–3) moves to the position before the second half card.  
  - **Example:** In trajectory H12, pressing K2 on a split blue configuration (B84 in 3, B10 in 4) shifts them to positions 2 and 3.  

**Unresolved Cases:**  
- Rules for **BOTH_LEFT** configurations for K1, K3, and K2 are not tested in the provided trajectory.  
- The behavior of K3 when both red cards are in the first half (BOTH_LEFT) is untested.  
- The rules for K2 when both blue cards are in the first half (BOTH_LEFT) are not observed.  

**Supported Rules:**  
- **K1 (Green):** SPLIT → move second-half green card to end.  
- **K3 (Red):** SPLIT → shift both right by one; BOTH_RIGHT → swap.  
- **K2 (Blue):** SPLIT → shift both left by one.  

**Notes:**  
- The rules are derived from the provided trajectory (H12) and assume consistency for the same key and case.  
- Other configurations (e.g., BOTH_LEFT) require further evidence to confirm.  
- The terminal reward of 0 in H12 indicates the goal was not reached within the budget, but individual steps may still be valid.

# State Prediction Q06 H12  

## Purpose  
Predict outcomes of key presses on card queues based on color-specific rearrangement rules for K1, K2, and K3.  

## When to Use  
When analyzing key press effects on card queues with color-assigned branches (BOTH_LEFT, BOTH_RIGHT, SPLIT).  

## Inputs / Expected Context  
- Current queue state (6-card sequence)  
- Key pressed (K1, K2, or K3)  
- Color assigned to the key (G, B, or R)  

## Workflow  
1. [reuse skill: card-rearrangement-based-on-branch | when: key color and branch | provides: card rearrangement]  
2. Generate new queue state based on the rearrangement action.  
3. Evaluate if the target state is reached.  

## Verification  
- Confirm that the action aligns with the branch type and color-specific rules  
- Ensure the queue state reflects the expected rearrangement  

## Constraints / Guardrails  
- Apply same rearrangement rule for identical key-color-branch combinations  
- Maintain 6 distinct cards in the queue  
- Use exact position mapping for card swaps/moves  

## Output  
Rearranged 6-card queue state after applying the determined action for the key press.
