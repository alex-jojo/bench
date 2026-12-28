---
name: state-prediction-q06-h02
description: |
  **Skill Output:**
---

**Skill Output:**

The rearrangement rules for keys K1, K2, and K3 are determined by the color-assigned branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) and the specific positions of the two cards of the color. Key observations from the trajectories:

1. **K1 (Green):**  
   - **BOTH_LEFT/SPLIT:** When both green cards are in the left half (positions 1–3) or split, the right green card moves to the left half.  
   - **BOTH_RIGHT:** When both green cards are in the right half (positions 4–6), they are swapped.  
   - **Example:** In the first step, green cards (G67 in 3, G40 in 6) are split. G40 moves to position 4 (left half).  

2. **K2 (Blue):**  
   - **SPLIT:** When blue cards are split, they are swapped with each other.  
   - **BOTH_LEFT/BOTH_RIGHT:** When both blue cards are in the same half, they are swapped.  
   - **Example:** In the second step, blue cards (B5 in 1, B73 in 6) are split and swapped to positions 6 and 5.  

3. **K3 (Red):**  
   - **SPLIT:** When red cards are split, the right red card moves to the right half.  
   - **BOTH_LEFT/BOTH_RIGHT:** When both red cards are in the same half, they are swapped.  
   - **Example:** In the final step, red cards (R21 in 3, R37 in 5) are split. R37 moves to position 6 (right half).  

**Unresolved Cases:**  
- **K2 (Blue):** In the third step, blue cards (B5 in 2, B73 in 5) are split, but no swap occurs. This contradicts the SPLIT rule for K2, suggesting exceptions or alternative interpretations.  
- **K3 (Red):** The rule for SPLIT (right card to right half) may not apply consistently in all cases.  

**Supported Rules:**  
- **K1 (Green):** SPLIT → right card moves to left half; BOTH_LEFT/BOTH_RIGHT → swap.  
- **K2 (Blue):** SPLIT → swap; BOTH_LEFT/BOTH_RIGHT → swap.  
- **K3 (Red):** SPLIT → right card moves to right half; BOTH_LEFT/BOTH_RIGHT → swap.  

**Unverified Possibility:**  
The inconsistent behavior of K2 in the third step (split without swap) may indicate a rule exception or alternative logic not captured by the current observations. Further trajectories are needed to confirm.  

**Trajectory ID:** H02  
**Observations:** The rules apply in most cases, but exceptions exist for K2 and K3 in certain SPLIT scenarios. The terminal reward of 0 indicates the goal was not reached within the budget.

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
[reuse skill: card-rearrangement-based-on-branch | when: key press and branch determined | provides: card rearrangement based on color and position]  

## Verification  
- Confirm that the action aligns with the branch type and color-specific rules  
- Ensure the queue state reflects the expected rearrangement  

## Constraints / Guardrails  
- Apply same rearrangement rule for identical key-color-branch combinations  
- Maintain 6 distinct cards in the queue  
- Use exact position mapping for card swaps/moves  

## Output  
Rearranged 6-card queue state after applying the determined action for the key press.
