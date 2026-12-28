# Predict K3 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Red) with SPLIT case, applying the color-based rearrangement rules for Red cards in split positions.

## Possible Strategies
1. Identify the key (K3) and its associated color (Red).
2. Locate both Red cards in the current queue.
3. Determine the case (SPLIT) based on their positions.
4. Apply the rearrangement rule for K3 with SPLIT: swap the Red card in the right half (positions 4-6) with the card in position 3.
5. Compute the next_state after rearrangement.

## Retrieved Lessons
- **K3 (Red) with SPLIT**: Swap the Red card in the right half with the card in position 3 (from state-prediction-q12-h17).
- **Color-based key-driven rules**: Ensure the same key and case use consistent rearrangement rules (color-based-key-driven-card-rearrangement-merged).
- **Position-dependent rules**: Apply specific swaps for SPLIT cases (state-prediction-q12-h17).

## Execution Checklist
- **Identify target color**: K3 → Red.
- **Locate Red cards**: Positions 1 (R98) and 6 (R38).
- **Determine case**: SPLIT (one in left half, one in right half).
- **Apply rule**: Swap Red card at position 6 (R38) with card at position 3 (G1).
- **Compute next_state**: 
  - New queue: [R98, B62, R38, G51, B54, G1].

## Cautions
- Assumes consistent color distribution (two Red cards in the queue).
- The rule for SPLIT may vary based on specific card positions, but follows the observed pattern from state-prediction-q12-h17.
- Current observations and environment feedback always override this skill.