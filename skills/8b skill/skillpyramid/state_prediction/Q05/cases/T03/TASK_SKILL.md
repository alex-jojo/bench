# Predict K3 Rearrangement for BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply color-specific rearrangement rules for K3's inspected color (G) when both cards are in the right half (BOTH_RIGHT case).

## Possible Strategies
1. Confirm K3's inspected color is Green (G)
2. Analyze current queue to identify both G cards' positions
3. Apply BOTH_RIGHT rule: move left G to position 1
4. Verify transformation matches expected pattern

## Retrieved Lessons
- From rearrangement-rules-for-keys-k1-k2-k3: K3's BOTH_RIGHT rule moves left G to position 1 (H01, H04, H11)

## Execution Checklist
- Confirm inspection color for K3 is G
- Verify both G cards are in positions 4-6 (current queue: G10 in 5, G11 in 6)
- Apply rule: move left G (position 5) to position 1
- Resulting queue: [G10, R51, R76, B42, B68, G11]

## Cautions
- Assumes rule consistency for K3/BOTH_RIGHT
- Verify position case analysis is correct before applying transformation
- Actions cost one press regardless of queue change

Current observations and environment feedback always override this skill.