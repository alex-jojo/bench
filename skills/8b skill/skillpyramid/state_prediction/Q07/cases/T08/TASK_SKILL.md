# Predict K3 Rearrangement for BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color G) when both G cards are in the right half (positions 4–6).

## Possible Strategies
1. Confirm the target color (G) and position case (BOTH_RIGHT) for K3.
2. Apply the specific rule for K3/BOTH_RIGHT: move the two G cards to positions 4 and 5, shifting other cards accordingly.

## Retrieved Lessons
- **K3/BOTH_RIGHT Rule**: From `state-prediction-q07-h12`, pressing K3 when both G cards are in positions 4–6 moves them to positions 4 and 5.
- **Card Movement Logic**: From `card-halves-rearrangement`, cards in the right half are shifted left when moving to the left half.

## Execution Checklist
1. **Verify Inspection Color**: Confirm K3 inspects color G.
2. **Check Position Case**: Ensure both G cards are in positions 4–6 (current queue: G85 at 4, G19 at 6).
3. **Apply Rule**: 
   - Move G19 (position 6) to position 5.
   - Shift B98 (originally at 5) to position 6.
4. **Generate Next State**: Resulting queue is [R41, B97, R29, G85, G19, B98].

## Cautions
- Assumes the rule for K3/BOTH_RIGHT is correctly applied as per `state-prediction-q07-h12`.
- No explicit rule provided in context for K3/BOTH_RIGHT, relying on inferred logic from trajectory data.
- Ensure the queue maintains six distinct cards in order after rearrangement.

Current observations and environment feedback always override this skill.