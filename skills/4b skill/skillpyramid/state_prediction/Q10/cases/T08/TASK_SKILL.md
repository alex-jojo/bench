# Predict Queue After Pressing K1 with Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with a split case, applying color-driven rearrangement rules based on the key's assigned color and the split case logic.

## Possible Strategies
1. Identify the two cards of the color assigned to K1 (G) in the current queue.
2. Determine if the cards are split (one in each half).
3. Apply the split case rule: move the left card of the split pair to the right half.
4. Simulate the rearrangement and predict the resulting queue.

## Retrieved Lessons
- **Color-Driven Card Rearrangement (state-prediction-q10-h16):** Cards are moved based on their color and position relative to the key's case.
- **Key-Color Rearrangement Rules (state-prediction-q10-h14):** Split cases involve swapping adjacent positions if possible.
- **Split Case Rule (state-prediction-q10-h19):** In split cases, the left card of the split pair is moved to the right half.

## Execution Checklist
1. **Locate G Cards:** Check positions 1–6 for both G cards.
   - Current queue: R75 (1), G42 (2), R80 (3), G81 (4), B51 (5), B97 (6).
   - G cards at positions 2 (left) and 4 (right) → split case.

2. **Apply Split Case Rule:**
   - Move the left G card (position 2) to the right half.
   - Swap G42 (position 2) with R80 (position 3), then with G81 (position 4).
   - Resulting positions: G81 (2), R80 (3), G42 (4).

3. **Predict Resulting Queue:**
   - R75 (1), G81 (2), R80 (3), G42 (4), B51 (5), B97 (6).

## Cautions
- Assumes split case rule is consistently applied.
- Invalid if G cards are not split across halves.
- Current environment feedback always overrides this skill.