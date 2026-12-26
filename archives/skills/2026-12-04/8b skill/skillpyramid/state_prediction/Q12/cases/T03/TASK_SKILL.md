# Predict K2 Queue Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color G) when both G cards are in the left half (positions 1–3).

## Possible Strategies
1. Identify the positions of both G cards in the current queue.
2. Apply the color-specific rule for K2 (G) in BOTH_LEFT cases: move both G cards to the front (positions 1–2), displacing existing cards in those positions to the right.
3. Validate the rearrangement against observed patterns from retrieved skills.

## Retrieved Lessons
- **color-position-rearrangement-schema**: BOTH_LEFT cases require moving cards to the opposite half. For K2 (G), this means shifting to positions 1–2.
- **state-prediction-q12-h03**: K2 in BOTH_LEFT moves both G cards to the front (positions 1–2), swapping with existing cards in those positions.
- **state-prediction-q12-h01**: K2 in BOTH_RIGHT moves the left G card to position 5, but this is not applicable here.

## Execution Checklist
- **Step 1**: Confirm both G cards are in positions 1–3 (current queue: G91 at 2, G68 at 3).
- **Step 2**: Apply K2 rule: Move G91 and G68 to positions 1 and 2. Displace existing card at position 1 (R77) to position 3.
- **Step 3**: Final queue: [G91, G68, R77, B76, B31, R51].

## Cautions
- Assumes consistent rules for K2 in BOTH_LEFT cases. No observed examples for K2 in BOTH_LEFT beyond this scenario.
- Action cost is incurred regardless of queue change.

Current observations and environment feedback always override this skill.