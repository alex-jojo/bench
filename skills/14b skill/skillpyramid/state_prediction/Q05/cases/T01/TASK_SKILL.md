# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (which inspects color R) when the R cards are in a SPLIT configuration (one in left half, one in right half).

## Possible Strategies
Apply the predefined permutation rule for K2 (R) in SPLIT configuration: swap positions 2 and 5 in the queue.

## Retrieved Lessons
- **color-branch-rearrangement**: Provides the foundation for key-specific color branch logic
- **state-prediction-q05-h14**: Demonstrates SPLIT-specific handling for K2 and R (swap positions 2 and 5)
- **state-prediction-q05-h03**: Shows queue prediction methodology for this instance

## Execution Checklist
1. Confirm the current queue state: [R47, G50, G67, R62, B53, B54]
2. Identify R cards: R47 (position 1) and R62 (position 4)
3. Verify SPLIT configuration: one R in left half (positions 1-3), one in right half (positions 4-6)
4. Apply K2-SPLIT rule: swap positions 2 and 5
5. Generate new queue: [R47, B53, G67, R62, G50, B54]

## Cautions
- Rule applies only to K2 with SPLIT configuration (positions 2 and 5 swap)
- Position boundaries are strict: left half = positions 1-3, right half = 4-6
- No other transformations should be applied for this key/branch combination

Current observations and environment feedback always override this skill.