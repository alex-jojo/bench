# Color-Branch Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1/K2/K3) based on color-specific rules and branch classification (BOTH_LEFT/BOTH_RIGHT/SPLIT).

## Possible Strategies
1. Identify the two cards of the inspected color in the queue
2. Classify their positions into a branch type
3. Apply the key-specific transformation rule for that branch

## Retrieved Lessons
- From `branch-aware-color-card-manipulation`: Use color-specific rules and position-dependent transformations for key presses
- From `state-prediction-q01-h12`: When K3 is pressed and green cards are in BOTH_RIGHT, swap them (e.g., positions 4 and 5 → swapped to 5 and 4)

## Execution Checklist
1. Identify green cards in the queue: G12 (position 4) and G58 (position 6)
2. Confirm branch type: BOTH_RIGHT (both cards in positions 4-6)
3. Apply K3 rule for BOTH_RIGHT: Swap the two green cards
4. Resulting queue: ["B34", "B66", "R64", "G58", "R53", "G12"]

## Cautions
- Rules are specific to key-color combinations and branch types
- Only applies when the branch matches the observed card positions
- No evidence for K3 when greens are SPLIT or BOTH_LEFT

Current observations and environment feedback always override this skill.