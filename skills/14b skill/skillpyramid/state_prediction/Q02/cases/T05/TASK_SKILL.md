# Color-Key Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final queue configuration after pressing a key (K1, K2, K3) that inspects a specific color (B, G, R) based on the spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the inspected color's cards.

## Possible Strategies
1. Identify the inspected color based on the key pressed (K1→B, K2→G, K3→R).
2. Determine the spatial configuration of the two cards of that color.
3. Apply the key-specific rearrangement rule for the identified configuration.
4. Compute the new queue state based on the applied rule.

## Retrieved Lessons
- **color-based-card-rearrangement-logic**: Provides schema for conditional card swaps based on color distribution and position halves.
- **conditional-color-based-card-rearrangement-strategy**: Offers high-level guidance for executing color-specific rearrangements.
- **state-prediction-q02-h04**: For K3 (R) with SPLIT configuration, move the left red card to front and swap the green card in position 1 with the red card in the right half.

## Execution Checklist
1. **Identify inspected color**: K3 inspects R.
2. **Locate R cards**: Positions 2 (R34) and 6 (R23) in the current queue [G32, R34, G16, B69, B46, R23].
3. **Determine position case**: SPLIT (one R in left half, one in right half).
4. **Apply rule from state-prediction-q02-h04**:
   - Move left R (position 2) to front (position 1).
   - Swap green card in position 1 (G32) with right R (position 6, R23).
5. **Compute resulting queue**:
   - After moving R34 to position 1: [R34, G32, G16, B69, B46, R23].
   - Swap position 1 (R34) with position 6 (R23): [R23, G32, G16, B69, B46, R34].

## Cautions
- Rules are based on limited observations and may not generalize to all configurations.
- Unobserved configurations (e.g., K3 with BOTH_LEFT or BOTH_RIGHT for R) require further validation.
- Environment feedback must override this skill if discrepancies arise.

Current observations and environment feedback always override this skill.