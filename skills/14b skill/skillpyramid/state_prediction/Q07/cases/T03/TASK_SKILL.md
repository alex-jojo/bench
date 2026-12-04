# Queue Rearrangement for K2 SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when red cards are in a SPLIT configuration (one in positions 1-3, one in positions 4-6).

## Possible Strategies
1. Identify red cards in current queue
2. Confirm SPLIT case (one red in first half, one in second)
3. Apply K2's SPLIT case rule: swap positions 1 and 5
4. Calculate new queue configuration

## Retrieved Lessons
- From `color-positional-rearrangement`: Case-specific transformation logic for SPLIT positions requires identifying card positions and applying predefined swaps
- From `state-prediction-q07-h02`: K2 press analysis confirms position 1 and 5 swap for SPLIT red cards
- From `state-prediction-q07-h04`: Key-specific rules must be explicitly applied after case detection

## Execution Checklist
1. Identify red cards in current queue (R88 and R12)
2. Verify SPLIT case: R88 in position 1 (front half), R12 in position 5 (back half)
3. Apply K2 SPLIT rule: Swap positions 1 and 5
4. Update queue to: [R12, B15, G93, B23, R88, G8]

## Cautions
- No explicit rules provided for K2's SPLIT case transformation - inferred from h02
- Must ensure exactly two red cards exist in queue
- Same key/case rule may vary between instances

Current observations and environment feedback always override this skill.