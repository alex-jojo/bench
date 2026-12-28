# Key-Color Rearrangement Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after applying key-color rearrangement rules for K2 with SPLIT case.

## Possible Strategies
1. Identify blue cards in current queue
2. Determine their positions (B83 at position 2, B5 at position 5)
3. Apply SPLIT case rule (swap blue cards)
4. Generate resulting queue

## Retrieved Lessons
- For K2 (Blue) with SPLIT case: swap the two blue cards

## Execution Checklist
- Locate both blue cards: B83 (position 2), B5 (position 5)
- Confirm positions are split (one in first half, one in second half)
- Swap blue cards at positions 2 and 5

## Cautions
- This skill only predicts outcomes, not executes actions
- Current observations and environment feedback always override this skill