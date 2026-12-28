# Predict K3 Press with R Inspection and BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (R inspection) with BOTH_LEFT case, applying the color-position branching rule for R in the left half.

## Possible Strategies
1. Identify R cards in current queue.
2. Confirm both R cards are in positions 1-3 (BOTH_LEFT case).
3. Apply K3's rearrangement rule: swap R cards between left and right halves.
4. Generate predicted queue state.

## Retrieved Lessons
- **color-position-branching-key-rearrangement**: Color-based positional branching (BOTH_LEFT) for K3 (R) requires swapping R cards between halves.
- **state-prediction-q10-h18**: K3 (R) in BOTH_LEFT swaps left R to right half and right R to left half.

## Execution Checklist
1. **Identify R cards**: Current queue has R30 (pos 2) and R17 (pos 3).
2. **Verify case**: Both R cards in positions 1-3 → BOTH_LEFT.
3. **Apply rule**: Swap R30 (pos 2) to right half (pos 4), R17 (pos 3) to left half (pos 2).
4. **Generate next_state**:
   - Position 1: G57
   - Position 2: R17
   - Position 3: B53
   - Position 4: R30
   - Position 5: G67
   - Position 6: B77

## Cautions
- Ensure same key/case uses consistent rule (swap between halves for BOTH_LEFT).
- Budget costs apply even for no-change presses.
- Color inspection determines rearrangement target (R for K3).
- Conflicting rules from different sources must be resolved by selecting the most specific or consistent one (e.g., state-prediction-q10-h18 for K3 in BOTH_LEFT).