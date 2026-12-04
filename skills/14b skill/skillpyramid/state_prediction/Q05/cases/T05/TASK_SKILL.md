# Color-Based Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Card-rearrangement-prediction for tasks involving key presses (K1, K2, K3) that trigger color-specific transformations based on the spatial distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT) of inspected colors.

## Possible Strategies
1. Identify the inspected color for the pressed key (K3 → G).
2. Locate both cards of that color in the queue.
3. Classify their positions into a case (BOTH_LEFT/BOTH_RIGHT/SPLIT).
4. Apply the corresponding rearrangement rule for the key and case.
5. Compute the resulting queue state.

## Retrieved Lessons
- From **state-prediction-q05-h10**: When K3 (G) has both cards in the left half (BOTH_LEFT), the rightmost G in the left half moves to the end of the queue.
- From **state-prediction-q05-h06**: K3 (G) in BOTH_RIGHT swaps positions 1 and 4 (though not applicable here).
- From **color-based-conditional-card-rearrangement**: Rules are color-specific and depend on the distribution case.

## Execution Checklist
1. Confirm the pressed key (K3) and its associated inspected color (G).
2. Identify both G cards in the current queue: G17 (pos 1), G2 (pos 3).
3. Classify as BOTH_LEFT (both in positions 1–3).
4. Apply the rule from **state-prediction-q05-h10**: Move the rightmost G in the left half (G2 at pos 3) to the end (pos 6).
5. Predict the new queue: [G17, R84, B60, B35, R34, G2].

## Cautions
- Assumes consistent rules across instances (e.g., K3/BOTH_LEFT always moves the rightmost left-half G to the end).
- No evidence for K3/BOTH_LEFT in some skills (e.g., state-prediction-q05-h06); rely on h10's confirmed behavior.
- Avoid applying rules for untested cases (e.g., K3/BOTH_RIGHT).

Current observations and environment feedback always override this skill.