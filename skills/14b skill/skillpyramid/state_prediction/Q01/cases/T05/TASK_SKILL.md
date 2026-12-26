# Branch-Aware Color Card Manipulation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1/K2/K3) by applying color-specific, branch-dependent rearrangement rules.

## Possible Strategies
1. Identify the two cards of the inspected color (R for K1)
2. Classify branch (SPLIT: one card in left half, one in right half)
3. Apply K1-specific SPLIT rule: move right-side red card to front, shift left-side red card right by one position

## Retrieved Lessons
- From state-prediction-q01-h16: K1 SPLIT moves rightmost R to front, shifts left R right
- From state-prediction-q01-h07: K1 SPLIT pattern confirmed with R card movement examples
- From state-prediction-q01-h12: Consistent rule application for key-branch pairs

## Execution Checklist
1. Locate both red cards in current queue: R87 (pos 1), R33 (pos 6)
2. Confirm SPLIT branch (pos 1 in left half, pos 6 in right half)
3. Execute K1 SPLIT rule:
   - Remove R33 (pos 6)
   - Insert R33 at front (pos 1)
   - Shift R87 from pos 1 to pos 2
   - Maintain order of other cards (G59, B80, B85, G1)

## Cautions
- Rules are specific to K1 and SPLIT branch; other key/branch combinations require different logic
- Assumes consistent rule application as observed in training data
- No evidence for K1 when red cards are BOTH_LEFT or BOTH_RIGHT

Current observations and environment feedback always override this skill.