# Key-Press State Prediction for Q04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Card-queue state prediction for instance Q04 when pressing K3 (inspects B) with SPLIT positional case

## Possible Strategies
1. Identify the two blue cards (B71 and B52) in the queue
2. Confirm SPLIT case (B71 in positions 1-3, B52 in positions 4-6)
3. Apply K3-specific rearrangement rule for SPLIT case
4. Predict new queue configuration based on rule

## Retrieved Lessons
- From state-prediction-q04-h05: When K3 is pressed and blue cards are SPLIT, move the left blue card to position 3 and the right blue card to position 5
- From key-color-positional-rearrangement-schema: The same key and case always use the same rearrangement rule

## Execution Checklist
1. Verify the inspected color for K3 is blue (B)
2. Locate both blue cards in the queue (B71 and B52)
3. Confirm SPLIT case: B71 in positions 1-3, B52 in positions 4-6
4. Apply rule: Move B71 to position 3 and B52 to position 5
5. Reconstruct queue with updated positions:
   - Original: [B71, G51, R45, R71, G42, B52]
   - After K3 press: [G51, R45, B71, R71, B52, G42]

## Cautions
- This rule applies specifically to instance Q04 and may not generalize to other instances
- No evidence exists for K3 behavior when blue cards are in BOTH_LEFT or BOTH_RIGHT cases
- Always verify against current observation and environment feedback

Current observations and environment feedback always override this skill.