# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1/K2/K3) based on the inspection color's position case (BOTH_LEFT/BOTH_RIGHT/SPLIT) and documented rearrangement rules for the Q09 instance.

## Possible Strategies
1. Identify the two cards of the inspection color (G for K3)
2. Determine their position case (BOTH_RIGHT in this scenario)
3. Apply the documented rearrangement rule for K3 + BOTH_RIGHT configuration

## Retrieved Lessons
- **swap-cards-across-halves-based-on-color-position**: Provides the core mechanism for repositioning cards based on color distribution patterns
- **state-prediction-q09-h13**: Demonstrates that pressing K3 with both green cards in the right half (BOTH_RIGHT) triggers a specific card swap pattern (e.g., position 2 ↔ 4 in observed examples)
- **state-prediction-q09-h09**: Shows that K3's BOTH_RIGHT case may involve splitting green cards across halves, though exact rules require verification

## Execution Checklist
1. Confirm inspection color for K3 is G
2. Locate both green cards in the queue: G81 (pos 5), G70 (pos 6)
3. Verify position case: BOTH_RIGHT (both in positions 4-6)
4. Apply K3 + BOTH_RIGHT rule from observed patterns:
   - From state-prediction-q09-h13, when both green cards are in the right half, pressing K3 triggers a position 2 ↔ 4 swap
   - Apply this rule to the current queue: swap position 2 (R56) with position 5 (G81)
5. Compute resulting queue: [R15, G81, B33, B96, R56, G70]

## Cautions
- The exact rearrangement rules for K3 + BOTH_RIGHT are based on partial evidence from trajectory H13
- Unobserved cases (e.g., K3 with green cards in positions 5-6) may require additional validation
- Always prioritize current observation and environment feedback over inferred patterns

Current observations and environment feedback always override this skill.