# Predict K3 Rearrangement for Both-Right Green Cards

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with green inspection color and BOTH_RIGHT position case, following standardized rearrangement rules.

## Possible Strategies
1. Confirm K3's inspected color is green (G) from inspection_colors
2. Locate both G cards in the current queue
3. Apply BOTH_RIGHT rule for K3: swap the two G cards
4. Verify the resulting queue configuration

## Retrieved Lessons
- From rearrangement-rules-for-keys-k1-k2-k3: K3's BOTH_RIGHT case requires swapping the two G cards in positions 4-6

## Execution Checklist
- Confirm inspected color is G (already verified via inspection_colors)
- Identify G card positions: G12 (position 4) and G58 (position 6)
- Apply BOTH_RIGHT rule: swap positions 4 and 6
- Resulting queue: [B34, B66, R64, G58, R53, G12]

## Cautions
- The action consumes one press even if the queue appears unchanged
- Verify positions are indeed in 4-6 before applying swap
- No other cards should be moved besides the two G cards

Current observations and environment feedback always override this skill.