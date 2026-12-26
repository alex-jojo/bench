# Key-Color Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Queue-state prediction for key-activated card rearrangements in instance Q04

## Possible Strategies
1. Identify target color cards based on pressed key (K1→R)
2. Determine positional case (BOTH_LEFT for R cards in positions 1-3)
3. Apply key-specific rule for this case (swap positions 4 and 6)
4. Compute new queue state based on observed patterns

## Retrieved Lessons
- From "key-color-positional-rearrangement-schema": 
  - Key-specific rules depend on color and positional case
  - Same key-case rule applies consistently within an instance
- From "state-prediction-q04-h16": 
  - When K1 (R) with BOTH_LEFT, swap positions 4 and 6 of the queue

## Execution Checklist
1. Confirm inspection color for K1 is R
2. Verify R cards are in BOTH_LEFT (positions 1-3)
3. Execute swap of positions 4 and 6 in the queue
4. Resulting queue: [R41, R73, B78, G8, G74, B69]

## Cautions
- Rules may vary between instances
- Positional cases must be accurately determined before applying rules
- This specific rule (swap positions 4-6 for K1/BOTH_LEFT) is based on limited evidence from H16

Current observations and environment feedback always override this skill.