# Key Press Rearrangement Rules Based on Color and Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with color G and case BOTH_LEFT.

## Possible Strategies
1. Identify the two Green cards in the current queue.
2. Confirm they are in positions 1 and 3 (BOTH_LEFT case).
3. Swap their order in the queue while preserving other cards.

## Retrieved Lessons
- **K3 (Green)**: Pressing K3 always reverses the order of the two Green cards, regardless of their initial positions (state-prediction-q05-h14).
- **BOTH_LEFT**: When both cards are in the left half, they are swapped with each other (key-press-rearrangement-color-position).
- **Queue preservation**: Non-inspected cards remain in their original positions (key-press-rearrangement-color-position).

## Execution Checklist
- **Step 1**: Locate Green cards in the current queue: G63 (position 1) and G61 (position 3).
- **Step 2**: Confirm case is BOTH_LEFT (both in positions 1–3).
- **Step 3**: Swap the two Green cards' positions.
- **Result**: G61, B74, G63, R61, B88, R68.

## Cautions
- Case determination depends on initial positions, not final outcomes.
- Swap action is guaranteed regardless of case.
- Current observations override any theoretical rules.