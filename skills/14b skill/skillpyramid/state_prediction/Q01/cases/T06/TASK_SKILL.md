# Color-Branch Queue Manipulation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after applying key-specific transformations based on color position branches (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Possible Strategies
1. Identify the two cards of the inspected color (R for K1)
2. Classify their positions into a branch (BOTH_LEFT here)
3. Apply the K1-BOTH_LEFT rule from observed patterns (swap the two red cards)

## Retrieved Lessons
- From `state-prediction-q01-h16`: K1-BOTH_LEFT requires swapping the two red cards (confirmed through multiple trajectories)
- From `branch-aware-color-card-manipulation`: Branch classification must strictly follow position ranges (positions 1-3 for BOTH_LEFT)

## Execution Checklist
1. Confirm the inspected color for K1 is red (R)
2. Locate both red cards in the queue: R78 (position 1) and R5 (position 3)
3. Verify they fall in BOTH_LEFT (positions 1-3)
4. Apply the transformation: swap the two red cards
5. Compute the new queue: [R5, B27, R78, G83, B43, G55]

## Cautions
- Only applies when both cards are in the left half (positions 1-3)
- No evidence for K1-BOTH_RIGHT scenarios
- Always verify branch classification before applying rules

Current observations and environment feedback always override this skill.