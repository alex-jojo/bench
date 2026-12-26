# Queue Prediction for K2 Press with Split G Cards

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for Q11 instance when pressing K2 with split G cards (one in positions 1-3, one in 4-6)

## Possible Strategies
1. Identify G card positions in current queue
2. Confirm SPLIT branch classification
3. Apply K2-SPLIT rearrangement rule (swap positions 4 and 6)
4. Generate new queue state based on rule

## Retrieved Lessons
- From state-prediction-q11-h13: K2 with SPLIT branch swaps positions 4 and 6
- From state-prediction-q11-h02: K2 actions involve specific position swaps/rotations
- From q11-key-branch-permutation-logic: Branch classification and key-specific rules are critical

## Execution Checklist
1. Verify current queue: [G11, R53, B53, B56, G31, R70]
2. Identify G cards at positions 1 and 5 (confirming SPLIT branch)
3. Apply K2-SPLIT rule: Swap positions 4 (B56) and 6 (R70)
4. Generate new queue: [G11, R53, B53, R70, G31, B56]

## Cautions
- Rule applies only to K2 with G color and SPLIT branch
- Assumes consistent rule application across states
- No evidence for K2-SPLIT rule in some retrieved skills
- Always verify branch classification before applying rule

Current observations and environment feedback always override this skill.