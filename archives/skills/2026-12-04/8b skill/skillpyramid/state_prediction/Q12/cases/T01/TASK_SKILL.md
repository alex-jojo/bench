# Predict K3 Press with SPLIT R Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Red) when the Red cards are in a SPLIT position case.

## Possible Strategies
1. Identify the positions of both Red cards in the current queue.
2. Apply the SPLIT case rule for Red (K3) based on observed patterns.
3. Generate the post-press queue configuration by moving the right Red card to the left half.

## Retrieved Lessons
- **K3 (Red) - SPLIT Case Rule:** Move the right Red card to the left half (positions 1–3). This aligns with the general rule from `state-prediction-q12-h10` and the example in `state-prediction-q12-h03` where the left Red card was moved to the front (position 1).
- **Position Mapping:** The current queue has Red cards at positions 1 (R98) and 6 (R38). Pressing K3 triggers the SPLIT rule, moving the right Red card (R38) to the left half.

## Execution Checklist
1. **Identify Red Positions:** Confirm Red cards are at positions 1 (R98) and 6 (R38).
2. **Apply SPLIT Rule:** Move the right Red card (R38 at position 6) to the left half (positions 1–3).
3. **Generate New Queue:** Swap R38 (position 6) with the first card in the left half (R98 at position 1). The new queue becomes: [R38, B62, G1, G51, B54, R98].

## Cautions
- Assumes the SPLIT case rule for Red is consistent with observed patterns.
- Requires exact position mapping; no further action is needed as the rule applies directly.
- The action consumes one budget unit even if the queue changes predictably.