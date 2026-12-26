# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 (which inspects color G) when both G cards are in the right half (positions 4-6).

## Possible Strategies
Apply the key-specific rearrangement rule for K3 and the BOTH_RIGHT branch configuration. This involves identifying the positions of both G cards, applying the predefined permutation for this key-branch combination, and generating the new queue state.

## Retrieved Lessons
- **color-branch-rearrangement**: Provides the foundational logic for applying key-specific permutations based on inspected color and branch type.
- **state-prediction-q05-h01**: Defines specific permutation rules for K3 when G cards are in BOTH_RIGHT configuration (swap positions 1 ↔ 4).
- **state-prediction-q05-h18**: Confirms that K3's rules are fully validated for all branch types, including BOTH_RIGHT.

## Execution Checklist
1. Verify the current queue: [R51, R76, B42, B68, G10, G11]
2. Confirm that both G cards (G10, G11) are in positions 5 and 6 (BOTH_RIGHT branch)
3. Apply the K3-BOTH_RIGHT rearrangement rule: Swap positions 1 ↔ 4
4. Generate new queue: [B68, R76, B42, R51, G10, G11]

## Cautions
- This solution assumes the rule "swap positions 1 ↔ 4" for K3-BOTH_RIGHT as defined in state-prediction-q05-h01.
- If additional rules or exceptions exist for this key-branch combination, they would need to be incorporated.
- The solution does not account for unobserved edge cases or variations in the rule table.

Current observations and environment feedback always override this skill.