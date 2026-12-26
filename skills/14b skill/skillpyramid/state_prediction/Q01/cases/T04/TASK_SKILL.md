# Color-Branch Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final queue state after pressing a key (K1/K2/K3) based on color-specific rules and position-case branching logic (BOTH_LEFT/BOTH_RIGHT/SPLIT).

## Possible Strategies
1. Identify the target color cards for the pressed key
2. Determine their position case (BOTH_LEFT/BOTH_RIGHT/SPLIT)
3. Apply the rule for the key-position case pair
4. Execute the transformation (swap/move) and verify the result

## Retrieved Lessons
- From `state-prediction-q01-h12`: When K2 is pressed and blue cards are in SPLIT, swap the two blue cards.
- From `state-prediction-q01-h16`: K2's SPLIT behavior consistently involves swapping the two blue cards.
- From `branch-aware-color-card-manipulation`: Position-case classification must strictly follow 1-based indexing (positions 1-3 = left half, 4-6 = right half).

## Execution Checklist
1. Identify blue cards in current queue: B83 (position 2), B5 (position 5)
2. Classify position case: SPLIT (one in left half, one in right half)
3. Apply K2-SPLIT rule: Swap the two blue cards
4. Execute swap: Exchange positions of B83 (pos 2) and B5 (pos 5)
5. Resulting queue: [G91, B5, G77, R73, B83, R58]

## Cautions
- Only applies when explicit rules exist for the key-position case pair
- Position indices are 1-based (not zero-based)
- No rules exist for untested key-position case combinations
- Always verify queue state after transformation

Current observations and environment feedback always override this skill.