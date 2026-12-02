---
name: state-prediction-q07-h17
description: |
  Skill: Rearranging Cards Based on Inspected Color's Position with Shared Case Handling
---

### Skill: Rearranging Cards Based on Inspected Color's Position

**Supported Rules:**
1. **When both cards of the inspected color are in the same half (BOTH_LEFT or BOTH_RIGHT):**  
   - Press the key to swap the two cards of the **other color** (not the inspected one) to move them toward split positions.  
   - Example:  
     - **K1 (B)**: If B cards are both in the right (positions 4–6), pressing K1 swaps **R cards** (positions 2 and 4) to split them.  
     - **K3 (G)**: If G cards are both in the left (positions 1–3), pressing K3 swaps **B cards** (positions 5 and 6) to split them.  

2. **When the inspected color is split (one in each half):**  
   - Press the key to move the **inspected color's cards** to the opposite half.  
   - Example:  
     - **K1 (B)**: If B cards are split (positions 1 and 4), pressing K1 moves them to the left (positions 1 and 3).  
     - **K2 (R)**: If R cards are split (positions 2 and 6), pressing K2 moves them to the left (positions 2 and 5).  

**Applicability:**  
- This rule applies during the trajectory in **H17**, where each key press systematically rearranges the queue by swapping the other color's cards or repositioning the inspected color's cards.  
- The final step (pressing **K2** when R cards are split) completes the goal by placing R cards in positions 2 and 6, aligning with the target configuration.  

**Unresolved Cases:**  
- The exact mechanism for swapping the other color's cards (e.g., K1 swaps R cards when B is in the right) is not explicitly defined. Alternative explanations (e.g., swapping the inspected color's cards directly) are ruled out by the observed outcomes.  
- The rule assumes that the same key and case always use the same rearrangement rule, but the specific logic for splitting or moving cards remains implicit.  

**Evidence:**  
- Trajectory **H17** successfully reaches the goal using these rules, confirming their validity in this instance.  
- Failed episodes (not shown here) may contain correct steps but lack the full sequence needed to reach the goal.  

**Note:** This skill is provisional and applies only to the observed conditions in this instance. Alternative behaviors may exist in other contexts.

## Workflow
1. [reuse skill: color-position-case-handling | when: determining color position cases | provides: classification and transformation rules]  
2. Based on the classified case (BOTH_LEFT, BOTH_RIGHT, SPLIT) and inspection_colors mapping:  
   - For BOTH_LEFT/BOTH_RIGHT: Swap the other color's cards to achieve split positions.  
   - For SPLIT: Move the inspected color's cards to the opposite half.  
3. Execute the transformation and verify alignment with the target configuration.  

## Constraints / Guardrails
- Assumes consistent rearrangement rules for the same key and case across all instances.  
- Does not handle untested cases (e.g., K1 in BOTH_LEFT) without additional evidence.  
- Requires the shared `color-position-case-handling` skill to be available for case classification.
