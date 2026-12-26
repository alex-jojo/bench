# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (Green) when both Green cards are in the left half (positions 1–3).

## Possible Strategies
Apply the color-specific rearrangement rule for K2 (Green) in BOTH_LEFT case: move the leftmost Green card to the right half (positions 4–6).

## Retrieved Lessons
- **color-based-card-rearrangement-rule**: Generalized logic for rearranging cards based on color and position.
- **state-prediction-q02-h19**: Specific rule for K2 (Green) in BOTH_LEFT case: move the leftmost Green card to the right half.
- **state-prediction-q02-h03**: For BOTH_LEFT, move the rightmost card to the right end (position 6).

## Execution Checklist
1. **Identify Target Color**: Confirm K2 corresponds to Green (G).
2. **Assess Position Distribution**: Verify both G cards are in positions 1–3 (BOTH_LEFT).
3. **Apply Rearrangement Logic**: 
   - For K2 in BOTH_LEFT, move the **leftmost G card** to the right half (positions 4–6).
4. **Execute Action**: Perform the rearrangement while preserving the same key-case rule.

## Cautions
- Assumes consistent behavior for K2/G in BOTH_LEFT case.
- If the leftmost G card is already in the right half, this rule may not apply.
- Verify position case before applying the rule to avoid incorrect predictions.

Current observations and environment feedback always override this skill.