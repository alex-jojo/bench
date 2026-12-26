# Color-Press State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1, K2, K3) based on the inspected color's spatial distribution (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Possible Strategies
1. Identify the inspected color via the pressed key (K2 → R).
2. Locate both cards of the inspected color in the current queue.
3. Determine their spatial distribution (SPLIT: one in positions 1–3, one in 4–6).
4. Apply the key-specific rule for the identified case (K2/SPLIT).

## Retrieved Lessons
- **color-based-conditional-card-rearrangement**: Key presses trigger color-specific rearrangements based on the spatial distribution of the inspected color's cards.
- **state-prediction-q05-h06**: For K2/SPLIT, red cards are swapped across the queue (e.g., positions 2 and 6 → positions 3 and 5).
- **state-prediction-q05-h10**: For K2/SPLIT, the two red cards' positions are swapped (e.g., positions 2 and 5 → positions 5 and 2).

## Execution Checklist
1. **Identify Inspected Color**: K2 → R.
2. **Locate Red Cards**: Current queue: R47 (pos 1), R62 (pos 4).
3. **Verify Position Case**: SPLIT (R47 in left half, R62 in right half).
4. **Apply Rule**: Swap the positions of the two red cards (K2/SPLIT rule).
   - R47 (pos 1) ↔ R62 (pos 4).
5. **Generate Predicted Queue**: [R62, G50, G67, R47, B53, B54].

## Cautions
- Rearrangement rules may vary between instances; ensure alignment with the current inspection_colors mapping.
- Position case definitions (BOTH_LEFT, SPLIT, BOTH_RIGHT) must match the task's explicit criteria.
- Budget constraints require precise action counting; avoid redundant presses.

Current observations and environment feedback always override this skill.