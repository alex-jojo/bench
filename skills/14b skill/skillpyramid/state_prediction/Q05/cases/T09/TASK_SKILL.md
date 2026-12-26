# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 (G inspection) when both G cards are in the left half (positions 1-3) for Instance Q05.

## Possible Strategies
Apply the key-specific permutation rule for K3 (G) with BOTH_LEFT branch type, which swaps the right G card to position 2 and moves the former position 2 card to the end of the queue.

## Retrieved Lessons
- **color-branch-rearrangement**: Provides general framework for key-specific color branch operations
- **state-prediction-q05-h15**: Defines K3+BOTH_LEFT rule as "swap right G card to position 2 and move former position 2 to end"
- **state-prediction-q05-h18**: Confirms K3's rules are fully validated for all branch types

## Execution Checklist
1. Identify G cards in current queue: G63 (position 1) and G61 (position 3)
2. Confirm BOTH_LEFT branch type (both G cards in positions 1-3)
3. Apply K3+BOTH_LEFT rule:
   - Swap position 3 (G61) to position 2
   - Move former position 2 (B74) to position 6
4. Construct new queue: [G63, G61, R61, B88, R68, B74]

## Cautions
- This rule applies specifically to K3 with BOTH_LEFT branch configuration
- Only valid for Instance Q05 with inspection_colors {"K1": "B", "K2": "R", "K3": "G"}
- Does not handle unobserved branch types or different key presses

Current observations and environment feedback always override this skill.