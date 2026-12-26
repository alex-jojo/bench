---
name: state-prediction-q04-h13
description: |
  Skill: Rearrangement by Color Position with SPLIT delegation
---

### Skill: Rearrangement by Color Position

**Rules Supported:**
- **BOTH_LEFT (Color in Positions 1-3):** When both cards of the assigned color are in the first three positions, press the key to move them to the front of the queue, reversing their order.  
- **BOTH_RIGHT (Color in Positions 4-6):** When both cards of the assigned color are in the last three positions, press the key to move them to the front of the queue, reversing their order.  
- **SPLIT (One card in each half):** [reuse skill: split-case-right-to-left | when: SPLIT | provides: SPLIT case rearrangement]

**Applicability:**
- The rules apply to the observed trajectory (H13) where key presses successfully rearranged cards to match the goal.  
- **Unresolved Cases:** The exact behavior for SPLIT cases is now fully delegated to the `split-case-right-to-left` skill, which handles moving the right card to the left half while preserving the left card's position.

**Evidence:**
- **BOTH_LEFT (K3, B):** Initial positions of B cards were 1 and 3 → reversed to 1 and 2.  
- **BOTH_RIGHT (K2, G):** Initial positions of G cards were 4 and 6 → reversed to 1 and 5.  

**Limitations:**
- The SPLIT case is now fully delegated to the `split-case-right-to-left` skill, which addresses the previously ambiguous behavior.  
- The trajectory does not test all possible configurations, so rules may not generalize to all scenarios.  

**Example:**  
- Pressing **K3** when both B cards are in the first half (BOTH_LEFT) reverses their order and moves them to the front.  
- Pressing **K1** when R cards are split (positions 3 and 5) delegates to the `split-case-right-to-left` skill, which moves the right card (position 5) to the left half while preserving the left card's position (position 3).

This skill is derived from the observed trajectory and applies to the recorded conditions, with the SPLIT case now fully abstracted into a reusable atomic operation.
