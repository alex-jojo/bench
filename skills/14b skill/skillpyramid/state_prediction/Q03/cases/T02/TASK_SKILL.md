# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for queue permutations after pressing K3 (inspect color B) with BOTH_RIGHT branch classification

## Possible Strategies
1. Confirm color inspection for K3 (B)
2. Validate position case (BOTH_RIGHT)
3. Apply permutation rule for K3-BOTH_RIGHT (swap positions 2 and 4)
4. Generate new queue state using rule table

## Retrieved Lessons
- [inspect-color-determine-branch-for-permutation] provides branch classification for color inspection
- [state-prediction-q03-h11] applies permutation rules after branch determination
- [state-prediction-q03-h14] confirms K3-BOTH_RIGHT rule: swap positions 2 and 4

## Execution Checklist
1. Verify current queue: G15 R45 G13 R61 B79 B78
2. Confirm inspection color for K3 is B (blue)
3. Identify positions of both B cards: positions 5 and 6 (BOTH_RIGHT case)
4. Apply K3-BOTH_RIGHT permutation rule: swap positions 2 and 4
5. Generate new queue state:
   - Position 1: G15
   - Position 2: R61 (previously position 4)
   - Position 3: G13
   - Position 4: R45 (previously position 2)
   - Position 5: B79
   - Position 6: B78

## Cautions
- Requires access to rule table for K3 permutations
- Assumes consistent rule application across instances
- Only applies to K3 with BOTH_RIGHT branch (both B cards in positions 4-6)
- Does not handle untested cases like K3-SPLIT or K3-BOTH_LEFT

Current observations and environment feedback always override this skill.