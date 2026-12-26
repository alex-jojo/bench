# Card Queue Prediction for K2 Press (SPLIT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (G) when the green cards are in a SPLIT configuration (one in first half, one in second half).

## Possible Strategies
1. Locate both green cards in the current queue
2. Confirm SPLIT branch type (one green in positions 1-3, one in 4-6)
3. Apply K2's SPLIT rearrangement rule (swap positions 3 ↔ 6)
4. Generate new queue state with only those positions changed

## Retrieved Lessons
- From `card-position-rearrangement`: Branch type determination is based on card positions relative to queue halves
- From `state-prediction-q12-h03`: K2 (G) SPLIT branch uses the rule "Swap positions 3 ↔ 6"

## Execution Checklist
1. [Current queue] B48 G49 B58 R10 G97 R30
2. [Identify G cards] Positions 2 (G49) and 5 (G97)
3. [Confirm SPLIT branch] Position 2 (first half) and position 5 (second half)
4. [Apply K2 SPLIT rule] Swap positions 3 (B58) and 6 (R30)
5. [New queue state] B48 G49 R30 R10 G97 B58

## Cautions
- Only applicable when exactly two green cards exist in the queue
- Assumes rule consistency for K2 SPLIT (swap 3 ↔ 6) across all states
- Does not handle unconfirmed cases or invalid states

Current observations and environment feedback always override this skill.