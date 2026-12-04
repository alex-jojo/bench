# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Card-rearrangement-state-prediction for K3 key press when color R cards are in BOTH_LEFT positions.

## Possible Strategies
Apply key-specific color-based rearrangement rules to the current queue state based on position case (BOTH_LEFT). For K3/R in BOTH_LEFT, rotate the first three elements left by two positions.

## Retrieved Lessons
- **color-based-card-rearrangement-logic**: Provides abstract schema for conditional card swaps based on color distribution and position halves.
- **conditional-color-based-card-rearrangement-strategy**: Offers high-level guidance for key-specific rules, selecting lower-level skills based on configuration.
- **state-prediction-q02-h03**: Confirms that K3/R with BOTH_LEFT triggers a left rotation of the first three elements.

## Execution Checklist
1. Identify R cards in current queue: R81 (position 1), R72 (position 3)
2. Verify BOTH_LEFT case: Both R cards in positions 1-3 ✅
3. Apply K3's rule for R/BOTH_LEFT: Rotate first three elements left by two positions
   - Original left half: [R81, G24, R72]
   - After rotation: [R72, R81, G24]
4. Maintain right half unchanged: [G91, B1, B97]

## Cautions
- Rearrangement rules may vary between instances
- Position case determination must be strictly based on current queue state
- Same key-case combination may have different effects in different states

Current observations and environment feedback always override this skill.