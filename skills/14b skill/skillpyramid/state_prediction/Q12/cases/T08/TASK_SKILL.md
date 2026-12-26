# Queue Prediction for K3 Press with SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (which inspects color R) when the two red cards are in a SPLIT configuration (one in positions 1-3, one in 4-6).

## Possible Strategies
1. Identify the two red cards in the queue
2. Confirm they are in a SPLIT configuration (one in first half, one in second half)
3. Apply the K3-SPLIT rearrangement rule from Q12 instance documentation
4. Generate the new queue state based on the rule

## Retrieved Lessons
- card-position-rearrangement: Provides general framework for color-based card reorganization
- state-prediction-q12-h03: Contains specific rules for Q12 instance with K3 and SPLIT case (confirmed rule: swap positions 1 ↔ 5 when red cards are split)

## Execution Checklist
1. Verify the current queue contains exactly two red cards
2. Confirm their positions are split (one in 1-3, one in 4-6)
3. Apply the K3-SPLIT rule: swap the positions of the two red cards across the queue halves
4. Reorder the queue by moving the red card from position 5 to position 1, and the red card from position 3 to position 5

## Cautions
- This rule is specific to Q12 instance and may not apply to other instances
- Requires precise knowledge of Q12's K3-SPLIT rule which may not be explicitly documented
- Only applicable when exactly two red cards exist in the queue

Current observations and environment feedback always override this skill.