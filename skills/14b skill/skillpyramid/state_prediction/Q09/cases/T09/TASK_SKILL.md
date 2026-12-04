# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1/K2/K3) with a specified color position case (BOTH_LEFT, BOTH_RIGHT, SPLIT) using color-specific rules derived from historical trajectories.

## Possible Strategies
Apply the shared repositioning mechanism to detect the color's card positions, then use Q09-specific rules for K3 (G) in the BOTH_LEFT case, which historically splits the green cards across the queue halves.

## Retrieved Lessons
- **swap-cards-across-halves-based-on-color-position**: Provides the core mechanism for detecting card positions and triggering repositioning.
- **state-prediction-q09-h09**: Documents that K3 (G) in BOTH_LEFT case splits green cards across the queue, observed in trajectory H09.
- **state-prediction-q09-h13**: Confirms that K3 (G) in BOTH_LEFT case triggers a split, though exact positions depend on historical patterns.

## Execution Checklist
1. Identify the two green cards (G25, G11) in the current queue.
2. Confirm both are in positions 1–3 (BOTH_LEFT case).
3. Apply the K3 (G) rule for BOTH_LEFT: split the green cards across the queue halves.
   - Move one green card to position 3 (left half) and the other to position 5 (right half).
4. Rearrange the remaining cards to maintain the queue length and order, shifting non-green cards as needed.

## Cautions
- This prediction assumes the historical rule for K3 (G) in BOTH_LEFT case applies consistently.
- No explicit rules exist for untested scenarios (e.g., K3 with greens in the right half).
- Environment feedback should always override this skill if discrepancies arise.

Current observations and environment feedback always override this skill.