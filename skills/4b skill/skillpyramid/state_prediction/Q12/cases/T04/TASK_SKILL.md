# Color-Specific Key-Driven Card Rearrangement Based on Positional Cases

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A color-positionally driven queue prediction task where pressing K3 (R) with BOTH_LEFT case swaps the two R cards within the left half.

## Possible Strategies
1. Identify the target color (R for K3).
2. Locate both R cards in the queue.
3. Apply BOTH_LEFT rule: swap the two R cards within the left half (positions 1–3).
4. Predict the resulting queue.

## Retrieved Lessons
- **color-specific-key-driven-card-rearrangement-based-on-positional-cases**: Abstracts the core logic of color-positionally driven rearrangements.
- **color-specific-key-driven-card-rearrangement**: Implements positional case rules (BOTH_LEFT/BOTH_RIGHT/SPLIT).
- **state-prediction-q12-h09**: Confirms that BOTH_LEFT involves swapping cards within the same half.

## Execution Checklist
1. **Identify Target Color**: K3 corresponds to color R.
2. **Locate Target Cards**: Find both R cards in the current queue.
3. **Determine Positional Case**: Confirm both R cards are in positions 1–3 (BOTH_LEFT).
4. **Apply Rearrangement Rule**: Swap the two R cards within the left half.
5. **Predict Resulting Queue**: After swapping, the queue becomes [G78, R17, R16, B25, G73, B88].

## Cautions
- Environmental state changes may override predicted outcomes; verify queue positions before applying rearrangement rules.
- If the target color's cards are not in the expected half, re-evaluate the case (e.g., SPLIT or BOTH_RIGHT).
- The same key and case must use consistent rules across all steps.