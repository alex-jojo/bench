# Predict Queue After K3 Press (G in BOTH_LEFT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (green) when both G cards are in the left half (BOTH_LEFT), following standardized rearrangement rules.

## Possible Strategies
1. **Verify Positional State**: Confirm both G cards are in positions 1–3 (BOTH_LEFT).
2. **Apply Rearrangement Rule**: Move both G cards to the right half (positions 4–6) based on the standardized rule for BOTH_LEFT.
3. **Predict Result**: Calculate the new queue configuration after the rearrangement.

## Retrieved Lessons
- **Standardized Rearrangement (color-position-rearrangement)**: BOTH_LEFT → move both cards to positions 4–6.
- **Color-Specific Rules (state-prediction-q05-h06)**: For K3 (G), BOTH_LEFT involves swapping G cards to the left half (positions 1–2), but this conflicts with general rules. Prioritize standardized rules for consistency.
- **Key Press Effects (state-prediction-q05-h10)**: K3 (G) in BOTH_LEFT swaps G cards to the left, but this may vary. Use the most reliable rule from the standardized skill.

## Execution Checklist
1. **Confirm Current Queue**: 
   - Current queue: [G63, B74, G61, R61, B88, R68]
   - G cards at positions 1 (G63) and 3 (G61) → BOTH_LEFT.
2. **Apply Rearrangement**:
   - Move both G cards to the right half (positions 4–6).
   - The new queue becomes: [B74, R61, B88, G63, G61, R68].
3. **Verify Action Cost**: Deduct 1 action regardless of queue change.

## Cautions
- **Rule Conflicts**: Some skills suggest swapping G cards to the left (positions 1–2), but the standardized rule prioritizes moving them to the right half (positions 4–6). Use the standardized rule for consistency.
- **Action Cost**: Always deduct 1 action, even if the queue remains unchanged.
- **Unverified Edge Cases**: The exact behavior for K3 in BOTH_LEFT may vary; rely on the standardized rule for predictability.

Current observations and environment feedback always override this skill.