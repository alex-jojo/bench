---
name: state-prediction-q07-h09
description: |
  **Skill Output:**
---

The key presses rearrange the two cards of the inspected color based on their positions:  
- **K1 (B)**: When both blue cards are in the **right half** (BOTH_RIGHT), they remain unchanged. When split, they are moved to the **right** (e.g., step 2).  
- **K2 (R)**: When both red cards are split, they are moved to the **left** (e.g., step 3, step 5).  
- **K3 (G)**: When green cards are split, they remain in their original positions, but other cards are swapped (e.g., step 1).  

**Rules Supported:**  
1. **Color-specific rearrangement**: Pressing a key moves the two cards of its color based on their initial positions (left/right/split).  
2. **Split behavior**: For K1, split cards move to the right; for K2, split cards move to the left. K3’s split behavior is ambiguous but leaves green cards in place.  
3. **Terminal reward**: Reaching the goal state (e.g., step 5) triggers a reward of 1.  

**Unresolved Cases:**  
- K3’s split behavior (step 1) does not follow a clear pattern, as green cards remain in place while other cards shift.  
- The exact mechanism for K3’s effect (e.g., swapping with other cards) is not fully explained by the data.  

**Evidence Cited:**  
- Trajectory H09, steps 1–5: Demonstrates K1, K2, and K3’s effects on card positions.  
- Final state matches the goal, confirming the skill’s validity in this instance.

# State-Prediction-Q07-H09

## Purpose
Execute key presses to rearrange the two cards of the inspected color based on their positions and color-specific rules, with verification of the goal state.

## When to Use
- When a key (K1, K2, K3) is pressed.
- When the two cards of the inspected color are in the same half (BOTH_LEFT/BOTH_RIGHT) or split (SPLIT).

## Inputs / Expected Context
- The current queue state with six distinct cards.
- The color assigned to the key (K1: B, K2: R, K3: G).
- The positions of the two cards of the inspected color.

## Workflow
1. Identify the two cards of the inspected color in the queue.
2. Determine their positions:  
   - BOTH_LEFT: Both cards in positions 1–3.  
   - BOTH_RIGHT: Both cards in positions 4–6.  
   - SPLIT: One card in each half.  
3. [reuse skill: key-press-color-position-adjustment | when: key pressed | provides: rearrange cards]  
4. Execute the rearrangement and return the updated queue.

## Verification
- Confirm the two cards of the inspected color are moved according to the position case and color-specific rules.  
- Check that the queue state reflects the rearrangement.  
- Validate that the goal state is reached (e.g., step 5) to trigger a reward of 1.

## Constraints / Guardrails
- The key press must be for the correct color (K1: B, K2: R, K3: G).  
- The position case (BOTH_LEFT/BOTH_RIGHT/SPLIT) must be determined accurately.  
- The rearrangement rules must be applied consistently for each color.  
- The budget is exhausted if the goal is not reached within the allowed actions.

## Output
The updated queue with the two cards of the inspected color rearranged based on the key press and position case, or a reward of 1 if the goal state is reached.
