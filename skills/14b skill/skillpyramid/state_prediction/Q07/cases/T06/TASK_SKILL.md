# Q07 K2 Rearrangement Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (which inspects red cards) when both red cards are in the left half (positions 1-3) in Instance Q07.

## Possible Strategies
1. Identify the two red cards in the current queue (R43 and R85)
2. Apply the K2-BOTH_LEFT rearrangement rule: swap positions 1 and 5
3. Construct the new queue state based on this transformation

## Retrieved Lessons
- From "state-prediction-q07-h03": When both R cards are in positions 1-3, pressing K2 swaps position 1 with position 5
- From "state-prediction-q07-h19": Confirmed K2-BOTH_LEFT behavior involves position 1 ↔ 5 swap
- From "q07-rearrangement-pattern": Branch determination must be accurate based on current card positions

## Execution Checklist
1. Confirm red cards are in positions 1-3 (current positions 1 and 2)
2. Apply the K2-BOTH_LEFT rule: swap cards at positions 1 and 5
3. Construct new queue:
   - Position 1: previously position 5 (B10)
   - Position 5: previously position 1 (R43)
   - All other positions remain unchanged

## Cautions
- This rule applies only when both red cards are in positions 1-3
- No data exists for K2-BOTH_RIGHT or K2-SPLIT scenarios
- Always verify position assignments before applying transformations

Current observations and environment feedback always override this skill.