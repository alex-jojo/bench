# Color-Based Key-Driven Card Rearrangement Merged

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue after pressing K1 with color B and case SPLIT, applying position-dependent rearrangement rules.

## Possible Strategies
1. Identify the key color (K1: Blue) and case (SPLIT).
2. Locate the two Blue cards in the queue.
3. Apply the SPLIT rule for K1: swap the front Blue card with position 2 and the back Blue card with position 5.
4. Generate the next_state by reordering the queue.

## Retrieved Lessons
- **K1 (B) with SPLIT**: Swap the front Blue card with position 2 and the back Blue card with position 5 (e.g., trajectory H17, step 1).
- **Position-dependent rules**: For SPLIT, the left Blue card moves to position 2, and the right Blue card moves to position 5 (e.g., trajectory H20, step 3).

## Execution Checklist
1. **Identify Key and Color**: Confirm K1 corresponds to Blue.
2. **Locate Blue Cards**: Check positions of Blue cards in the current queue.
3. **Determine Case**: Verify the Blue cards are split (one in positions 1–3, one in 4–6).
4. **Apply SPLIT Rule**: 
   - Move the Blue card in position 2 (front) to position 2 (no change).
   - Move the Blue card in position 6 (back) to position 5.
5. **Generate next_state**: Rearrange the queue by swapping positions 5 and 6.

## Cautions
- Ensure the key-color mapping is correct (K1: Blue).
- Verify the case determination matches the current queue state.
- Avoid budget exhaustion by only performing necessary actions.
- Rules may vary for untested cases (e.g., K1 in BOTH_LEFT or K3 in BOTH_LEFT).