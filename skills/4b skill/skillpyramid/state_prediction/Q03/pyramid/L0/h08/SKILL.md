---
name: state-prediction-q03-h08
description: |
  **Skill Output:**
---

**Skill Output:**

The provisional skill is that pressing a key (K1, K2, or K3) swaps the two cards of the assigned color with the two cards of the opposite color in the same half of the queue. This rule applies when the two cards of the color are in the same half (BOTH_LEFT or BOTH_RIGHT), and the action involves swapping them with the two opposite-color cards in the same half. When the two cards are split (SPLIT), the rule is not explicitly defined, but the trajectory shows that the key press still alters the queue, suggesting a different mechanism for split cases. 

**Supported Rules:**
1. **Color-Specific Swap (Same Half):** When both cards of the key's color are in the same half (BOTH_LEFT or BOTH_RIGHT), pressing the key swaps the two color cards with the two cards of the opposite color in the same half.
2. **Split Case Ambiguity:** When the two cards are split (SPLIT), the action is not clearly defined by the rule, but the trajectory indicates that the key press still affects the queue, implying a different mechanism (e.g., moving the color cards to the front or rearranging based on the color's inspection).

**Unresolved Cases:**
- The exact mechanism for SPLIT cases (e.g., when one card is in each half) is not fully determined by the provided trajectory. The skill does not specify how the key press affects the queue in such scenarios.
- The rule for swapping opposite-color cards in the same half may not apply universally, as some steps (e.g., step 3) involve swapping cards without clear opposite-color pairing.

**Cited Trajectories:**
- **H08**: The steps demonstrate the color-specific swap rule in both BOTH_LEFT (step 1) and BOTH_RIGHT (step 3) cases. The final goal is achieved through a series of such swaps.
