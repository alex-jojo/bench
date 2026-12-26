# Key-Press Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1/K2/K3) based on the inspected color's position case (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the inspection color based on the key pressed (K1: G, K2: B, K3: R)
2. Locate both cards of the inspection color in the queue
3. Determine the position case (BOTH_LEFT, BOTH_RIGHT, SPLIT)
4. Apply the key-specific rearrangement rule for the identified case
5. Compute the new queue configuration based on the rule

## Retrieved Lessons
- **key-color-configuration-rearrangement**: Provides framework for color-based key actions, emphasizing that the same key and configuration use consistent rules.
- **state-prediction-q10-h04**: Associates K2 (B) with SPLIT case handling, though split-case behavior is untested in some trajectories.
- **state-prediction-q10-h08**: Suggests for K2 (B) in SPLIT case, the left B moves to position 2 and the right B to position 5.

## Execution Checklist
1. **Identify inspection color**: For K2, the inspection color is B (blue).
2. **Locate both B cards**: In the current queue `[R93, B96, G52, G9, B50, R68]`, the B cards are at positions 2 (B96) and 5 (B50).
3. **Determine position case**: B96 is in the left half (positions 1–3), B50 is in the right half (positions 4–6) → **SPLIT**.
4. **Apply K2 (B) SPLIT rule**: 
   - Based on **state-prediction-q10-h08**, pressing K2 in SPLIT case moves the left B to position 2 and the right B to position 5.
   - Since B96 is already in position 2 and B50 is already in position 5, the queue remains unchanged.
5. **Compute new queue**: The queue remains `[R93, B96, G52, G9, B50, R68]`.

## Cautions
- Rearrangement rules for SPLIT cases are less well-documented and may vary between trajectories.
- Position case determination must be precise (e.g., positions 1–3 vs. 4–6).
- Assumes deterministic environment behavior; if rules are inconsistent, the prediction may be incorrect.

Current observations and environment feedback always override this skill.