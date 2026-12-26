# Predict K1 Press with Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color G) with SPLIT case, applying color-based rearrangement rules.

## Possible Strategies
1. Identify the two G cards in the current queue.
2. Confirm the SPLIT case (one G card in each half).
3. Apply the K1/G/SPLIT rule: move the left G card to the front, leave the right G card in its position.
4. Generate the predicted queue state.

## Retrieved Lessons
- **color-based-card-rearrangement**: Use color-specific swaps and positional rules for K1/G/SPLIT.
- **state-prediction-q03-h19**: For SPLIT case, move the left card of the key's color to the front while keeping the right card in its position.
- **state-prediction-q03-h03**: For K1/G/SPLIT, swap split cards with middle positions (positions 3 and 5), but this conflicts with h19's rule. Prioritize h19's rule for consistency.

## Execution Checklist
1. **Locate G cards**: Identify both G cards in the current queue.
   - Current queue: B1 (1), G94 (2), B30 (3), R58 (4), R74 (5), G1 (6).
   - G cards are at positions 2 (left half) and 6 (right half) → SPLIT case.

2. **Apply K1/G/SPLIT rule**:
   - Move the left G card (position 2: G94) to the front (position 1).
   - Leave the right G card (position 6: G1) in its position.

3. **Generate new queue**:
   - New queue: G94 (1), B1 (2), B30 (3), R58 (4), R74 (5), G1 (6).

4. **Verify**:
   - Confirm the queue reflects the SPLIT rule (left G moved to front, right G remains).
   - Ensure the terminal reward (1) is achieved if the queue matches the goal state.

## Cautions
- Assumes consistent rearrangement rules for same key/case combinations.
- If environmental feedback contradicts expected behavior, adjust the rule (e.g., if swapping middle positions is required instead of moving to front).
- The goal state may not be achievable within the budget, so prioritize valid key presses over terminal rewards.