# Queue Rearrangement Prediction for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K1 (which inspects green cards) when the position case is SPLIT, using instance-specific rules for Q08.

## Possible Strategies
1. Identify both green cards in the queue
2. Confirm they are in SPLIT configuration (one in left half, one in right half)
3. Apply Q08-specific K1/SPLIT rule: swap positions 1 and 4
4. Calculate resulting queue configuration

## Retrieved Lessons
- color-position-inspection-and-action: Provides atomic logic for identifying color pairs and configurations
- state-prediction-q08-h05: Defines Q08-specific rule for K1/SPLIT as "swap positions 1 and 4"
- state-prediction-q08-h16: Confirms rule consistency across states for same key/configuration

## Execution Checklist
1. Verify current queue: R90 G81 B46 G83 R53 B68
2. Identify green cards: G81 (position 2) and G83 (position 4)
3. Confirm SPLIT configuration (position 2 in left half, position 4 in right half)
4. Apply K1/SPLIT rule: swap positions 1 (R90) and 4 (G83)
5. Resulting queue: G83 G81 B46 R90 R53 B68

## Cautions
- Rule applies strictly to Q08 instance
- Position case may change after action but this is acceptable
- No validation for untested configurations in this instance
- Rule is fixed as "swap positions 1 and 4" regardless of card colors

Current observations and environment feedback always override this skill.