# Board State Prediction for Instance P12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell (I) with glyph g1 in instance P12, using observed transition rules from prior trajectories.

## Possible Strategies
Apply the universal cell-flip operation first, then apply glyph-specific neighbor rules based on the original board state, clipping at boundaries and avoiding chained reactions.

## Retrieved Lessons
- **cell-value-flip** provides the atomic operation to toggle the clicked cell's value (0↔1)
- **state-prediction-p12-h09** establishes that clicking g1 on 1 triggers a right-neighbor flip (if within bounds)
- **state-prediction-p12-h14** confirms that clicking g1 on 1 toggles the cell and potentially affects the down neighbor (but only if it exists)
- **state-prediction-p12-h08** shows that edge cases (like clicking I at column 3) may not trigger neighbor changes

## Execution Checklist
1. Identify the clicked cell (I) and its glyph (g1)
2. Confirm the clicked cell's original value (1)
3. Apply the [cell-value-flip] operation to toggle I from 1→0
4. Check if glyph g1 on 1 requires neighbor updates:
   - Based on **state-prediction-p12-h09**, attempt to flip the right neighbor (column 4, which is out-of-bounds)
   - Since the right neighbor does not exist, skip this step
5. Apply all changes simultaneously using the original board state
6. Final board state: 110111010

## Cautions
- Conflicting rules exist for g1 on 1 (some suggest right neighbor, others suggest down neighbor)
- Edge cases (like clicking I at column 3) may not trigger neighbor changes
- Always use the original board state for simultaneous updates
- No intermediate rewards; only terminal reward for matching the goal

Current observations and environment feedback always override this skill.