# Color-Based Queue Rearrangement for K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Define a unified framework for color-inspection-triggered queue rearrangements, enabling hierarchical reuse of patterns without merging or replacing individual skills.

## Possible Strategies
1. Identify the positions of the two R cards in the current queue.
2. Determine if they are in a SPLIT case (one in each half).
3. Apply the rearrangement rule for K2 and SPLIT case: swap the left R with the fifth card and the right R with the first card.
4. Generate the new queue state.

## Retrieved Lessons
- **color-based-queue-manipulation**: Abstracts shared procedural logic for color-based queue rearrangements.
- **key-press-rearrangement-color-queue-pattern**: Synthesizes common rules across all lower-level skills.
- **state-prediction-q03-h09**: Provides specific rules for K2 (R) in SPLIT case, including swapping R cards with opposite-half cards.

## Execution Checklist
1. **Locate R cards**: Identify positions of both R cards in the current queue.
   - Current queue: G37 (1), R60 (2), B28 (3), G89 (4), B21 (5), R89 (6).
   - R cards are at positions 2 (left) and 6 (right), confirming SPLIT case.

2. **Apply SPLIT rule for K2 (R)**:
   - Swap the left R (position 2) with the fifth card (B21).
   - Swap the right R (position 6) with the first card (G37).

3. **Generate new queue**:
   - After swaps: [R89, B21, B28, G89, R60, G37].

## Cautions
- Assumes consistent rules for K2 and SPLIT case based on observed trajectories.
- Does not account for environmental changes beyond the given context.
- If the R cards are in a different configuration (e.g., BOTH_LEFT/BOTH_RIGHT), the rule may differ and requires further testing.

Current observations and environment feedback always override this skill.