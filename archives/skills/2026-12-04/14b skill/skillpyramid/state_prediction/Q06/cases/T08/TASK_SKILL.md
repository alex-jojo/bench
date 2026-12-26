# Queue Prediction for K1 Press with SPLIT G Cards

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final queue configuration after pressing K1 when the inspected color (G) cards are in SPLIT positions (one in left half, one in right half).

## Possible Strategies
Apply key-specific transformation rules based on the distribution of the inspected color (G for K1). For SPLIT cases, move the rightmost G card to the end of the queue (position 6) while maintaining the relative order of other cards.

## Retrieved Lessons
- **color-distribution-based-rearrangement**: Card rearrangement depends on color distribution and key-specific transformations. For K1, G cards are inspected, and their spatial distribution determines the transformation.
- **hierarchical-card-rearrangement-framework**: Modular application of transformation rules based on key and position case. For K1/SPLIT, use observed patterns from provisional skills like state-prediction-q06-h15.

## Execution Checklist
1. **Identify inspected color**: K1 corresponds to color G.
2. **Locate G cards**: In the current queue [B37, B17, G34, G52, R92, R41], G cards are at positions 3 (G34) and 4 (G52).
3. **Verify SPLIT case**: One G card (G34) in left half (positions 1-3), one G card (G52) in right half (positions 4-6).
4. **Apply K1/SPLIT rule**: Move the rightmost G card (G52 at position 4) to the end of the queue (position 6).
5. **Predict new queue**: The G52 moves to position 6, and the other cards shift to fill the gap.

## Cautions
- Exact rearrangement rules for SPLIT cases may require additional context not explicitly provided in the task description.
- Avoid applying rules for untested cases (e.g., K1's behavior for BOTH_LEFT or BOTH_RIGHT if not documented).
- Ensure no assumptions are made about untested cases; rely on observed patterns from provisional skills.

Current observations and environment feedback always override this skill.