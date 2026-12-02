---
name: state-prediction-q07-h05
description: |
  Skill Output
---

### Skill Output

**Provisional Skill:**  
When pressing a key, if the two cards of the assigned color are in the **same half** (BOTH_LEFT or BOTH_RIGHT), they are **swapped** to the left or right half. If the two cards are **split** (one in each half), they are **swapped** to the left and right halves.  

**Supported Rules:**  
1. **BOTH_LEFT/BOTH_RIGHT:**  
   - For K3 (G): When both G cards are in the left half (positions 1–3), they are swapped to the left half (e.g., from positions 2–3 to 1–2).  
   - For K1 (B): When both B cards are split (positions 3–4), they are swapped to the left and right halves (e.g., B75 to position 6, B87 to position 3).  
   - For K2 (R): When both R cards are split (positions 3–4), they are swapped to the left and right halves (e.g., R22 to position 4, R81 to position 5).  

2. **SPLIT:**  
   - For K1 (B): Split cards are swapped to the left and right halves.  
   - For K2 (R): Split cards are swapped to the left and right halves (e.g., R22 to position 4, R81 to position 5).  

**Unresolved Cases:**  
- The rule for SPLIT when pressing K2 (R) in step 4 (R cards in positions 3–4 → positions 4–5) does not strictly align with swapping, suggesting alternative rearrangement logic (e.g., moving to the right half).  
- The rule for SPLIT may vary depending on the key, as K1 and K2 produce different outcomes in split cases.  

**Evidence:**  
- Trajectory H05: Steps 1, 2, and 4 demonstrate swapping for BOTH_LEFT/BOTH_RIGHT and SPLIT scenarios.  
- Step 3 (K2 press with no change) confirms that a key press may leave the queue unchanged, costing an action.  
- The terminal reward (1) confirms the goal was reached within the budget, validating the effectiveness of the key presses.  

**Alternative Explanations:**  
- The rearrangement rules for SPLIT may depend on the key’s color (e.g., K1 swaps, K2 moves to right half).  
- The rule for BOTH_LEFT/BOTH_RIGHT may involve swapping, but the exact positions depend on the key’s assigned color.  

# Key-Press-Color-Position-Adjustment

## Purpose
Execute a key press to rearrange the two cards of the inspected color based on their initial positions and color-specific rules.

## When to Use
- When a key (K1, K2, K3) is pressed.
- When the two cards of the inspected color are in the same half (BOTH_LEFT/BOTH_RIGHT) or split (SPLIT).

## Inputs / Expected Context
- The current queue state with six distinct cards.
- The color assigned to the key (K1: B, K2: R, K3: G).
- The positions of the two cards of the inspected color.

## Workflow
[reuse skill: key-press-color-position-adjustment | when: pressing a key | provides: rearrangement of two cards based on color and position]

## Verification
- Confirm the two cards of the inspected color are moved according to the position case and color-specific rules.
- Check that the queue state reflects the rearrangement.

## Constraints / Guardrails
- The key press must be for the correct color (K1: B, K2: R, K3: G).
- The position case (BOTH_LEFT/BOTH_RIGHT/SPLIT) must be determined accurately.
- The rearrangement rules must be applied consistently for each color.

## Output
The updated queue with the two cards of the inspected color rearranged based on the key press and position case.
