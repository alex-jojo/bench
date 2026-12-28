# Color-Based Key Rearrangement for K3 Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with SPLIT case when the inspection color is green.

## Possible Strategies
1. Identify the positions of the two green cards in the current queue.
2. Apply the SPLIT case rule for K3 (green) based on observed patterns.
3. Rearrange the queue according to the derived rule.

## Retrieved Lessons
- **K3 (Green) SPLIT Rule**: Move the left green card to the right half and the right green card remains in the right half (from state-prediction-q09-h11).
- **K3 (Green) SPLIT Rule**: Swap the two green cards when they are split (from state-prediction-q09-h02).
- **K3 (Green) SPLIT Rule**: Move the right green card to the left half (from state-prediction-q09-h15).

## Execution Checklist
1. **Locate Green Cards**: Identify the positions of the two green cards in the current queue.
   - Current queue: B73 (1), R94 (2), G13 (3), B22 (4), R84 (5), G84 (6).
   - Green cards at positions 3 and 6 (SPLIT case).

2. **Apply SPLIT Rule**:
   - Based on state-prediction-q09-h11: Move the left green card (position 3) to the right half.
   - Based on state-prediction-q09-h15: Move the right green card (position 6) to the left half.
   - Based on state-prediction-q09-h02: Swap the two green cards.

3. **Generate New Queue**:
   - If swapping (state-prediction-q09-h02): Swap positions 3 and 6.
   - Resulting queue: B73, R94, G84, B22, R84, G13.

## Cautions
- Assumes consistent rearrangement rules for same key/case combinations.
- May need adjustment if environment feedback contradicts expectations.
- The rule for K3 SPLIT is ambiguous based on conflicting observations, so the final decision relies on the most supported rule (swapping the two green cards).