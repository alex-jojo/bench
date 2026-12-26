# Key-Branch Queue Transformation for K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deterministic queue rearrangement for K2 presses when the inspected color R cards are in BOTH_RIGHT positions (4-6)

## Possible Strategies
1. Identify R cards in current queue (positions 4-6)
2. Apply K2's BOTH_RIGHT rule: swap positions 3 and 5
3. Generate new queue state based on position mapping

## Retrieved Lessons
- From state-prediction-q08-h05: K2/R/BOTH_RIGHT swaps positions 3 and 5 (confirmed in multiple examples)
- From state-prediction-q08-h10: Consistent rule for K2/BOTH_RIGHT is position 3 ↔ 5 swap
- From key-branch-rearrangement-framework: Rules are deterministic and key-branch specific

## Execution Checklist
1. Confirm current queue: [G47, G18, B8, R87, R96, B59]
2. Verify R cards are in positions 4-6 (R87 at 4, R96 at 5)
3. Apply transformation: swap position 3 (B8) with position 5 (R96)
4. Resulting queue: [G47, G18, R96, R87, B8, B59]

## Cautions
- Rule applies only when R cards are in BOTH_RIGHT configuration
- Assumes deterministic rule (position 3 ↔ 5 swap) as validated in multiple instances
- No evidence for alternative rules in this specific branch

Current observations and environment feedback always override this skill.